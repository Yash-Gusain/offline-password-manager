import os
import hashlib
import getpass

MASTER_FILE = "data/master.hash"

def hash_password(password: str) -> bytes:
    salt = b"static_salt_for_demo"  # later improve
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        100_000
    )

def setup_master_password():
    print("🔐 Set Master Password")
    pwd1 = getpass.getpass("Enter password: ")
    pwd2 = getpass.getpass("Confirm password: ")

    if pwd1 != pwd2:
        print("❌ Passwords do not match")
        return False

    hashed = hash_password(pwd1)
    with open(MASTER_FILE, "wb") as f:
        f.write(hashed)

    print("✅ Master password set")
    return True

def verify_master_password():
    if not os.path.exists(MASTER_FILE):
        return setup_master_password()

    pwd = getpass.getpass("Enter master password: ")
    hashed = hash_password(pwd)

    with open(MASTER_FILE, "rb") as f:
        stored_hash = f.read()

    if hashed == stored_hash:
        print("✅ Login successful")
        return pwd
    else:
        print("❌ Wrong password")
        return None
