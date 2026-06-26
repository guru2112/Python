def withdraw(amount, balance):
    while amount > balance:
        print("Insufficient funds. Please enter a smaller amount.")
        amount = float(input("Enter the amount to withdraw: ")) 
    return balance - amount

def deposit(amount, balance):
    while amount<0:
        print("Enter the valid amount")

    return balance + amount

def login(username, password):
    if username == check_user and password == check_pass:
        print("Login successful!")
        is_logged_in = True
    else:
        print("Invalid username or password. Please try again.")
        is_logged_in = False

def logout():
    if is_logged_in == True: 
        print("You have been logged out.")
        return False

running = True
is_logged_in = login(is_logged_in)
balance = 0 

print("Set up account credentials")
username= input("Enter your username: ")
password = input("Enter your password: ")

while running:
    if not is_logged_in:
        print("1: Login")
        print("2: Exit")

        new_step = (input("Enter the number of next step: "))

        match new_step:

            case "1":
                check_user=input("Enter your username: ")
                check_pass=input("Enter your password: ")
                print(login(check_user, check_pass))
            case "2":
                print("Bye Bye !!!!!")
                running = False
            case _:
                print("Enter valid input")

    else:
        print("1: Check Balance")
        print("2: Deposit")
        print("3: Withdraw")
        print("4: Logout")
        print("5: Exit")

        next_step=input("Enter the number of action you have to perform: ")

        match next_step:
            case "1":
                print("Current balance: ", balance)

            case "2":
                amount=input("Enter the amount to deposit: ")
                print(deposit(amount, balance))

            case "3":
                withdraw=input("Enter the amount to withdraw: ")
                print(withdraw(withdraw, balance))
            
            case "4":
                print(logout)

            case "5":
                print("Bye Bye !!!")
                running = False