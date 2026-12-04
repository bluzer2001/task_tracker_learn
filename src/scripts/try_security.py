from src.auth.password_hasher import PasswordHasher


hasher = PasswordHasher()


hashed = hasher.hash("123456")


print(hashed)
# print(hasher.verify("123456", hashed))
