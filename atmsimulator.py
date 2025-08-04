"""
1. Check Balance
2. Deposit Money
3. Withdraw Money
4. Exit
"""
balance = 5000
pin = 1234

def check_balance():
    password = int(input("Enter the PIN: "))
    if password == pin:
        print("Your account balance is:", balance)
    else:
        print("Wrong PIN!")

def dep_money():
    global balance
    password = int(input("Enter the PIN: "))
    if password == pin:
        deposit = int(input("Enter amount to deposit: "))
        balance += deposit
        print("Your new balance is:", balance)
    else:
        print("Wrong PIN!")

def withd_money():
    global balance
    password = int(input("Enter the PIN: "))
    if password == pin:
        withdraw = int(input("Enter amount to withdraw: "))
        if withdraw > balance:
            print("Insufficient balance!")
        else:
            balance -= withdraw
            print("Withdrawal successful. New balance is:", balance)
    else:
        print("Wrong PIN!")

def exitt():
    print("Thank you for using the ATM. Goodbye!")
    exit()

while True:
    print("\n1. Check Balance\n2. Deposit Money\n3. Withdraw Money\n4. Exit")
    Task = input("Enter your choice (1-4): ")

    if Task == "1":
        check_balance()
    elif Task == "2":
        dep_money()
    elif Task == "3":
        withd_money()
    elif Task == "4":
        exitt()
    else:
        print("Invalid choice. Please try again.")

    

    
