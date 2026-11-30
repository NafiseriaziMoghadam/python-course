
balance = 1000000

while True:
    print("===== ATM MENU =====")
    print("1. Check Balance")
    print("2. Withdraw Money")
    print("3. Deposit Money")
    print("4. Exit")

    choice = input("Select an option: ")

    if choice == "1":
        print("Your balance is:", balance)

    elif choice == "2":
        amount = int(input("Enter withdrawal amount: "))

        if amount <= 0:
            print("Invalid amount!")

        elif amount <= balance:
            balance = balance - amount
            print("Withdrawal successful!")
            print("Remaining balance:", balance)

        else:
            print("Insufficient balance!")

    elif choice == "3":
        amount = int(input("Enter deposit amount: "))

        if amount > 0:
            balance = balance + amount
            print("Deposit successful!")
            print("New balance:", balance)

        else:
            print("Invalid amount!")

    elif choice == "4":
        print("Thank you for using ATM!")
        break

    else:
        print("Invalid option! Please try again.")
