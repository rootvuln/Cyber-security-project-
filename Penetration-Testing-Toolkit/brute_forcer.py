import time

# Dummy password checker (to simulate brute-force logic)
def login(username, password):
    correct_password = "admin123"
    return password == correct_password

def brute_force(username, wordlist):
    print(f"\n🔐 Starting brute-force on user: {username}")
    for pwd in wordlist:
        print(f"Trying password: {pwd}")
        if login(username, pwd):
            print(f"✅ Password FOUND: {pwd}")
            return pwd
        time.sleep(0.5)
    print("❌ Password not found in wordlist.")
    return None

if __name__ == "__main__":
    user = input("Enter username: ")
    # You can change or load this list from a file
    passwords = ["1234", "admin", "letmein", "admin123", "root"]
    brute_force(user, passwords)