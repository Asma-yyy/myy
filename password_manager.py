import json
import os
import hashlib

# Simple Password Manager without cryptography library

def save_passwords(data, filename="passwords.json"):
    with open(filename, "w") as file:
        json.dump(data, file)
    print("✅ Saved!")

def load_passwords(filename="passwords.json"):
    if not os.path.exists(filename):
        return {}
    with open(filename, "r") as file:
        return json.load(file)

def check_master(master):
    saved = "5f4dcc3b5aa765d61d8327deb882cf99"
    return hashlib.md5(master.encode()).hexdigest() == saved

def add_password(data, site, username, password):
    data[site] = {"username": username, "password": password}
    print(f"✅ Password for {site} saved!")

def get_password(data, site):
    if site in data:
        print(f"👤 Username: {data[site]['username']}")
        print(f"🔑 Password: {data[site]['password']}")
    else:
        print("❌ Site not found!")

def delete_password(data, site):
    if site in data:
        del data[site]
        print(f"🗑️ {site} deleted!")
    else:
        print("❌ Site not found!")

def search_password(data, keyword):
    found = False
    for site in data:
        if keyword.lower() in site.lower():
            print(f"✅ {site} - {data[site]['username']}")
            found = True
    if not found:
        print("❌ Not found!")

if __name__ == "__main__":
    print("=" * 40)
    print("   🔐 PASSWORD MANAGER")
    print("=" * 40)

    master = input("Enter master password: ")
    if master != "password123":
        print("❌ Wrong master password!")
        exit()

    print("✅ Login successful!")
    data = load_passwords()

    while True:
        print("\n1. Add  2. Get  3. Delete  4. Search  5. Exit")
        choice = input("Choice: ")

        if choice == "1":
            s = input("Site: ")
            u = input("Username: ")
            p = input("Password: ")
            add_password(data, s, u, p)
            save_passwords(data)
        elif choice == "2":
            get_password(data, input("Site: "))
        elif choice == "3":
            delete_password(data, input("Site: "))
            save_passwords(data)
        elif choice == "4":
            search_password(data, input("Keyword: "))
        elif choice == "5":
            print("👋 Goodbye!")
            break