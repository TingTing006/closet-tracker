import runpy
from pathlib import Path
from unittest.mock import MagicMock, Mock

import pytest
from alembic import context
from alembic.util import CommandError
from sqlalchemy import create_engine, event, text
from sqlalchemy.exc import SQLAlchemyError

from app import check_db, config, database

TEST_URL = "postgresql+psycopg://tester:demo%40pw%25@db.invalid:5432/test?sslmode=require"


@pytest.fixture(autouse=True)
def isolated_settings(monkeypatch, tmp_path):
    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.delenv("database_url", raising=False)
    monkeypatch.setattr(config, "ENV_FILE", tmp_path / ".env")
    clear_engine = database.get_engine.cache_clear
    clear_engine()
    yield
    clear_engine()


def test_env_file_and_precedence(monkeypatch, tmp_path):
    config.ENV_FILE.write_text(f"DATABASE_URL={TEST_URL}\n", encoding="utf-8")
    monkeypatch.chdir(tmp_path.parent)
    settings = config.load_settings()
    assert settings.database_url.get_secret_value() == TEST_URL
    assert "demo" not in repr(settings)
    assert "demo" not in str(settings)
    assert settings.model_dump() == {}

    override = TEST_URL.replace("require", "verify-full")
    monkeypatch.setenv("DATABASE_URL", override)
    assert config.load_settings().database_url.get_secret_value() == override


@pytest.mark.parametrize(
    "value",
    [
        None,
        "demo-invalid",
        TEST_URL.replace("psycopg", "psycopg2"),
        TEST_URL.replace("5432", "bad-port"),
        TEST_URL.replace("%40", "@"),
        TEST_URL.replace("db.invalid", "bad host"),
        TEST_URL.replace("demo%40pw%25", ""),
        TEST_URL.split("?")[0],
        TEST_URL.replace("require", "disable"),
        TEST_URL + "&sslmode=disable",
    ],
)
def test_bad_config_is_safe(monkeypatch, value, caplog):
    if value is not None:
        monkeypatch.setenv("DATABASE_URL", value)
    with pytest.raises(RuntimeError, match="DATABASE_URL") as exc:
        config.load_settings()
    assert "demo" not in str(exc.value) + caplog.text
    assert exc.value.__context__ is None


def test_engine_is_lazy_and_reused(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", TEST_URL)
    engine = database.get_engine()
    try:
        assert database.get_engine() is engine
        assert engine.url.password == "demo@pw%"
        assert "demo" not in repr(engine)
        assert engine.hide_parameters
        assert engine.pool.size() == 2
        assert engine.pool.checkedin() == engine.pool.checkedout() == 0
    finally:
        engine.dispose()


@pytest.mark.parametrize("outcome", ["unfinished", "error", "commit"])
def test_session_lifecycle(monkeypatch, outcome):
    engine = create_engine("sqlite://")
    monkeypatch.setattr(database, "get_engine", lambda: engine)
    actions = []
    event.listen(engine, "rollback", lambda conn: actions.append("rollback"))
    event.listen(engine, "commit", lambda conn: actions.append("commit"))
    event.listen(engine, "checkin", lambda conn, record: actions.append("checkin"))
    try:
        dependency = database.get_session()
        session = next(dependency)
        assert session.scalar(text("SELECT 1")) == 1
        if outcome == "error":
            with pytest.raises(ValueError, match="request failed"):
                dependency.throw(ValueError("request failed"))
        else:
            if outcome == "commit":
                session.commit()
            with pytest.raises(StopIteration):
                next(dependency)
        assert not session.in_transaction()
        assert actions == ["commit" if outcome == "commit" else "rollback", "checkin"]
    finally:
        engine.dispose()


def test_connection_failure_is_safe(monkeypatch, capsys):
    failure = Mock(side_effect=SQLAlchemyError(TEST_URL))
    monkeypatch.setattr(check_db, "get_engine", failure)
    with pytest.raises(SystemExit) as exc:
        check_db.main()
    assert "demo" not in str(exc.value) + capsys.readouterr().err
    assert exc.value.__suppress_context__


def test_migration_scope(monkeypatch):
    script = Path(__file__).resolve().parents[1] / "alembic" / "env.py"
    engine = MagicMock()
    connection = engine.connect.return_value
    monkeypatch.setattr(database, "get_engine", lambda: engine)
    monkeypatch.setattr(context, "is_offline_mode", lambda: False)
    monkeypatch.setattr(context, "configure", Mock())
    monkeypatch.setattr(context, "begin_transaction", MagicMock())
    monkeypatch.setattr(context, "run_migrations", Mock())

    connection.dialect.default_schema_name = "auth"
    with pytest.raises(CommandError):
        runpy.run_path(str(script))
    context.run_migrations.assert_not_called()

    connection.dialect.default_schema_name = "public"
    runpy.run_path(str(script))
    options = context.configure.call_args.kwargs
    assert options["target_metadata"] is database.Base.metadata
    assert options["include_schemas"] is False
    assert not options["include_name"]("unmanaged", "table", {})
    context.run_migrations.assert_called_once()
