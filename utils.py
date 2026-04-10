import hashlib
import secrets

def hash_password(password):
    salt = secrets.token_hex(16)
    hashed = hashlib.sha256((salt + password).encode()).hexdigest()
    return f"{salt}:{hashed}"

def verify_password(password, stored):
    salt, expected = stored.split(":")
    actual = hashlib.sha256((salt + password).encode()).hexdigest()
    return actual == expected
