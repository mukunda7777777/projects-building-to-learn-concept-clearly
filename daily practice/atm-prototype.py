# Smart ATM Simulation
#first we will required functions
def greet_customer():
    print(f"Welcome to Smart ATM, Guest!")
def display_menu():
    print("Please select an option:")
    print("1. Check Balance")
    print("2. Withdraw Cash")
    print("3. Deposit Cash")
    print("4. Exit")
def check_balance(balance):
    print(f"Your current balance is: ${balance:.2f}")    
def withdraw_cash(balance):
    amount = float(input("Enter the amount to withdraw: "))
    if amount > balance:
        print("Insufficient funds.")
    else:
        balance -= amount
        print(f"You have withdrawn ${amount:.2f}. Your new balance is ${balance:.2f}.")
    return balance
def deposit_cash(balance):
    amount = float(input("Enter the amount to deposit: "))
    balance += amount
    print(f"You have deposited ${amount:.2f}. Your new balance is ${balance:.2f}.")
    return balance
def salutation(name):
    print(f"Thanks for visiting, {name}")

#now we will start the main loop
def main():
    balance = 1000.00  # Initial balance
    greet_customer()
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-4): ")
        
        if choice == '1':
            check_balance(balance)
        elif choice == '2':
            balance = withdraw_cash(balance)
        elif choice == '3':
            balance = deposit_cash(balance)
        elif choice == '4':
            salutation("Guest")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()