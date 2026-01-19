import base64
import hashlib
from cryptography.fernet import Fernet

def derive_key(master_password: str) -> bytes:
    digest = hashlib.sha256(master_password.encode()).digest()
    return base64.urlsafe_b64encode(digest)

def get_fernet(master_password: str) -> Fernet:
    key = derive_key(master_password)
    return Fernet(key)
    