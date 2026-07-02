from sqlalchemy import text

from app.database.engine import engine

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version();"))

        print("=" * 60)
        print("ATHENA AI DATABASE CONNECTED SUCCESSFULLY")
        print("=" * 60)
        print(result.scalar())
        print("=" * 60)

except Exception as e:
    print(e)
