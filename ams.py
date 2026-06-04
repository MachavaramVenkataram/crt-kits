VALID_PIN = "999"
account_balance = 0

print("WELCOME TO  ATM")
for attempt in range(3):
    pin = input("Enter your 4-digit PIN: ").strip()
    if pin == VALID_PIN:
        break
    print("Incorrect PIN. Try again.")
else:
    print("Too many wrong attempts. Card blocked.")
    exit()

while True:
    print("\nATM MENU")
    print("1. Deposit")
    print("2. Withdrawal")
    print("3. Balance Inquiry")
    print("4. Exit")

    choice = input("Choose an option (1-4): ").strip()

    if choice == '1':
        try:
            amount = float(input("Enter amount to deposit: "))
            if amount <= 0:
                print("Enter a positive amount.")
                continue
            account_balance += amount
            print(f"Deposit successful. New balance: {account_balance:.2f}")
        except ValueError:
            print("Invalid amount.")

    elif choice == '2':
        try:
            amount = float(input("Enter amount to withdraw: "))
            if amount <= 0:
                print("Enter a positive amount.")
                continue
            if amount > account_balance:
                print("Insufficient balance.")
                continue
            account_balance -= amount
            print(f"Withdrawal successful. New balance: {account_balance:.2f}")
        except ValueError:
            print("Invalid amount.")

    elif choice == '3':
        print(f"Current balance: {account_balance:.2f}")

    elif choice == '4':
        print("Thank you for using the ATM. Goodbye!")
        break

    else:
        print("Invalid option. Please choose 1-4.")
