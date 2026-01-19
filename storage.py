import json
import os

VAULT_FILE = "data/vault.enc"

def load_vault(fernet):
    if not os.path.exists(VAULT_FILE):
        return {}

    with open(VAULT_FILE, "rb") as f:
        encrypted_data = f.read()

    decrypted = fernet.decrypt(encrypted_data)
    return json.loads(decrypted.decode())

def save_vault(vault, fernet):
    data = json.dumps(vault).encode()
    encrypted = fernet.encrypt(data)

    with open(VAULT_FILE, "wb") as f:
        f.write(encrypted)
