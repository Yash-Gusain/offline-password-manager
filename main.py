print("🚀 main.py started")
from password_tools import generate_password, check_strength
from auth import verify_master_password
from crypto_utils import get_fernet
from storage import load_vault, save_vault
import getpass


def menu():
    print("""
1. Add password manually
2. View password
3. List services
4. Delete password
5. Generate secure password
6. Exit
""")


def main():
    master = verify_master_password()
    if not master:
        return

    fernet = get_fernet(master)
    vault = load_vault(fernet)

    while True:
        menu()
        choice = input("Choose: ").strip()

        
        if choice == "1":
            service = input("Service name: ")
            username = input("Username: ")
            password = getpass.getpass("Password: ")

            vault[service] = {
                "username": username,
                "password": password
            }

            save_vault(fernet, vault)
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
            if not vault:
                print("(empty)")
            for s in vault:
                print("-", s)

        
        elif choice == "4":
            service = input("Service name: ")
            if service in vault:
                del vault[service]
                save_vault(fernet, vault)
                print("🗑️ Deleted")
            else:
                print("❌ Not found")

        
        elif choice == "5":
            service = input("Service name: ")
            username = input("Username: ")

            try:
                length = int(input("Password length (min 8): "))
                password = generate_password(length)
                strength = check_strength(password)

                vault[service] = {
                    "username": username,
                    "password": password
                }

                save_vault(fernet, vault)

                print("🔐 Generated Password:", password)
                print("💪 Strength:", strength)
                print("✅ Saved")

            except ValueError:
                print("❌ Invalid length (must be a number ≥ 8)")

       
        elif choice == "6":
            print("👋 Goodbye")
            break

        else:
            print("❌ Invalid choice")


if __name__ == "__main__":
    main()
