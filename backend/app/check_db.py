from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.database import get_engine


def main() -> None:
    try:
        with get_engine().connect() as connection:
            if connection.scalar(text("SELECT 1")) != 1:
                raise SystemExit("Unexpected database response.")
    except RuntimeError:
        raise SystemExit("Check DATABASE_URL in backend/.env or the environment.") from None
    except SQLAlchemyError:
        raise SystemExit("Database check failed. Check network, credentials and TLS.") from None
    print("Database check passed.")


if __name__ == "__main__":
    main()
