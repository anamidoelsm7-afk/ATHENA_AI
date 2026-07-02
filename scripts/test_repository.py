from app.database.repositories.user_repository import UserRepository
from app.database.session import SessionLocal

print("1- Start")

db = SessionLocal()
print("2- Session created")

repo = UserRepository(db)
print("3- Repository created")

user = repo.create(
    username="admin",
    email="admin@athena.ai",
    password_hash="123456",
)

print("4- User created")
print(user)

print(user.id)
print(user.username)

db.close()

print("5- Finished")
