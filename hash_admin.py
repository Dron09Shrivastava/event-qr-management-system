import bcrypt

password = "admin@12345"

hashed = bcrypt.hashpw(
    password.encode("utf-8"),
    bcrypt.gensalt()
)

print(hashed.decode("utf-8"))