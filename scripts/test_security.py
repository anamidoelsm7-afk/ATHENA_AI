from app.core.security import (
    create_access_token,
    hash_password,
    verify_password,
    verify_token,
)

password = "Athena123"

hashed = hash_password(password)

print("Password:", password)
print("Hash:", hashed)

print("Verify:", verify_password(password, hashed))

token = create_access_token({"sub": "admin"})

print("Token:")
print(token)

payload = verify_token(token)

print("Payload:")
print(payload)
