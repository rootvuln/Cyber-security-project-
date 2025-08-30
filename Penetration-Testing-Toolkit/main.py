import subprocess

def menu():
    while True:
        print("\n🛠️ Penetration Testing Toolkit")
        print("1. Port Scanner")
        print("2. Brute Forcer")
        print("3. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            subprocess.run(["python", "port_scanner.py"])
        elif choice == '2':
            subprocess.run(["python", "brute_forcer.py"])
        elif choice == '3':
            print("👋 Exiting toolkit.")
            break
        else:
            print("❌ Invalid choice. Try again.")

if __name__ == "__main__":
    menu()