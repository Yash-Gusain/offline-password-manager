print("🚀 main.py started")
from auth import verify_master_password
from crypto_utils import get_fernet
from storage import load_vault, save_vault
import getpass


def menu():
    print("\n1. Add Password")
    print("2. View Password")
    print("3. List Services")
    print("4. Delete Password")
    print("5. Exit")

def main():
    master = verify_master_password()
    if not master:
        return

    fernet = get_fernet(master)
    vault = load_vault(fernet)

    while True:
        menu()
        choice = input("Choose: ")

        if choice == "1":
            service = input("Service name: ")
            username = input("Username: ")
            password = getpass.getpass("Password: ")

            vault[service] = {
                "username": username,
                "password": password
            }
            save_vault(vault, fernet)
            print("✅ Saved")

        elif choice == "2":
            service = input("Service name: ")
            if service in vault:
                print("Username:", vault[service]["username"])
                print("Password:", vault[service]["password"])
            else:
                print("❌ Not found")

        elif choice == "3":
            print("Saved services:")
            for s in vault:
                print("-", s)

        elif choice == "4":
            service = input("Service name: ")
            if service in vault:
                del vault[service]
                save_vault(vault, fernet)
                print("🗑️ Deleted")
            else:
                print("❌ Not found")

        elif choice == "5":
            print("👋 Goodbye")
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
