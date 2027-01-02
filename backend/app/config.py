from pathlib import Path

from pydantic import Field, SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict, SettingsError
from sqlalchemy.engine import make_url
from sqlalchemy.exc import ArgumentError

ENV_FILE = Path(__file__).resolve().parents[1] / ".env"


class _Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file_encoding="utf-8", extra="ignore", hide_input_in_errors=True
    )
    database_url: SecretStr = Field(repr=False, exclude=True)

    @field_validator("database_url")
    @classmethod
    def validate_url(cls, value: SecretStr) -> SecretStr:
        url = make_url(value.get_secret_value())
        if (
            url.drivername != "postgresql+psycopg"
            or not all((url.username, url.password, url.host, url.database))
            or "@" in url.host
            or any(char.isspace() for char in value.get_secret_value())
            or (url.port is not None and not 1 <= url.port <= 65535)
            or url.query.get("sslmode") not in ("require", "verify-ca", "verify-full")
            or url.query.keys() - {"sslmode", "sslrootcert"}
        ):
            raise ValueError("Expected a TLS-enabled PostgreSQL Psycopg URL")
        return value


def load_settings() -> _Settings:
    try:
        return _Settings(_env_file=ENV_FILE)
    except (ValueError, ArgumentError, OSError, SettingsError):
        # Raw parser errors and Pydantic error details can contain the input.
        pass
    raise RuntimeError(
        "Missing or invalid DATABASE_URL. Check backend/.env or the environment."
    )
