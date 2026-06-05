name = None
surname = None
city = None
year = None
current_hobbies = None
age = None

while True:
    username = input("Enter your username: ")

    if username.lower() == "admin":
        print("Username cannot be 'admin'")

    elif len(username) < 8:
        print("Username must be at least 8 characters")

    elif not username.isalnum():
        print("Username can only contain letters and numbers (no spaces or symbols)")

    else:
        print("Username created!")
        break


while True:
    password = input("Enter your password: ")

    if len(password) < 8:
        print("Password must be at least 8 characters")

    elif not any(char.isdigit() for char in password):
        print("Password must contain at least one number")

    elif not any(char.isupper() for char in password):
        print("Password must contain at least one uppercase letter")

    elif not any(char.islower() for char in password):
        print("Password must contain at least one lowercase letter")

    else:
        login_attempts = 0
        print("Strong password!")
        break


while True:
    if login_attempts >= 3:
        print("Login attempt limit reached")
        break

    login_username = input("Enter your username: ")
    login_password = input("Enter your password: ")

    if login_username == username and login_password == password:
        print("Login successful")
        break
    else:
        login_attempts += 1
        print(f"Invalid username or password. Attempts remaining {3 - login_attempts}")


while True:
    print("============================")
    print("          MENU                    ")
    print("=============================")
    print("1. View profile")
    print("2. Change password")
    print("3. Log out")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        while True:
            if name and surname and city and year and current_hobbies and age:
                print(f"\n--- {username}'s PROFILE ---")
                print(f"Name: {name} {surname}")
                print(f"Age: {age}")
                print(f"City: {city}")
                print(f"Birth Year: {year}")
                print(f"Hobbies: {current_hobbies}")
                print(f"Account Password: {password}")
                break
            else:
                name = input("Enter a name: ")
                surname = input("Enter a surname: ")
                city = input("Enter a city: ")
                while True:
                    year = input("Enter a year: ")

                    if year.isdigit():
                        year = int(year)
                        break
                    else:
                        print("Year must be an integer")

                current_hobbies = input("Enter hobbie(s): ")
                while True:
                    age = input("Enter a age: ")

                    if age.isdigit():
                        age = int(age)
                        break
                    else:
                        print("Age must be an number")


    elif choice == 2:
        print("\nChange password")

        while True:
            new_password = input("Enter your new password: ")

            if new_password == password:
                print("New password cannot be the same as your last")

            elif len(new_password) < 8:
                print("Password must be at least 8 characters")

            elif not any(char.isdigit() for char in new_password):
                print("Password must contain at least one number")

            elif not any(char.isupper() for char in new_password):
                print("Password must contain at least one uppercase letter")

            elif not any(char.islower() for char in new_password):
                print("Password must contain at least one lowercase letter")

            else:
                password = new_password
                print("Password updated!")
                break

    elif choice == 3:
        print("\nLogging out")
        break