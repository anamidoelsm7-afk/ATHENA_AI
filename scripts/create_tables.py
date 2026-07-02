# استيراد النماذج حتى يسجلها SQLAlchemy
import app.database.models  # noqa: F401
from app.database.base import Base
from app.database.engine import engine

Base.metadata.create_all(bind=engine)

print("✅ Tables created successfully.")
