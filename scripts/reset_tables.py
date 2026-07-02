import app.database.models  # noqa: F401
from app.database.base import Base
from app.database.engine import engine

print("Dropping tables...")
Base.metadata.drop_all(bind=engine)

print("Creating tables...")
Base.metadata.create_all(bind=engine)

print("Done.")
