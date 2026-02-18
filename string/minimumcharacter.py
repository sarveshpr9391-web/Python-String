password = input("Enter your password: ")

if len(password) >= 8:
    print("Password length is valid ✅")
else:
    print("Password must be at least 8 characters long ❌")
