"""
## Creating Tables"""



# accounts_table={account:password}
accounts_table={78901564:89065,78965436:765432,78543210:908765}
# users_table = {account:[amount,Name,email]}
users_table = {78901564:[1000,'Ashwin','ashwinraj1216@gmail.com'],
               78965436:[2000,'Tejha','ravi2002@gmail.com'],
               78543210:[3000,'Sai','sai2005@gmail.com']}


# functions
# Login Function
def login(username:int,password:int):
    print("Login-page")
    print()
    # Checking if account number exists
    if username in accounts_table:
        if password == accounts_table[username]:
            print("Login Sucessfull")
            print()
            return True
        else:
            print("Invalid Password")
            print()
            return False
    else:
        print("User Not Found")
        print()
        return False


# Withdrawal Function
def withdrawal(account:int,withdraw_amount:int):
    print("Withdraw-Page")
    print()
    # Check for account in users table
    if account in users_table:
        amount = users_table[account][0]
        # Checking amount is sufficient or not
        if amount >= withdraw_amount:
            users_table[account][0] -= withdraw_amount
            print(f'f209B {withdraw_amount} withdrawal sucessfull ')
        else:
            print("Insufficient Balance")
    else:
        print("User Not Found")

# Deposit Function
def deposit(account:int,deposit_amount:int):
    print("Deposit-Page")
    print()
    # Checking account in users table
    if account in users_table:
        # Validating amount
        if deposit_amount > 0:
            users_table[account][0] += deposit_amount
            print(f"{deposit_amount} deposit successfull and current balance is: {users_table[account][0]}")
            print()
        else:
            print("Check with your deposit amount")
    else:
        print("User not found")

# Transfer Function
def transfer(sender:int,receiver:int,transfer_amount:int):
    print("Transfer-Page")
    print()
    if sender in users_table:
        amount = users_table[sender][0]
        if receiver in users_table:
            # Checking amount is sufficient or not
            if amount >= transfer_amount:
                users_table[sender][0] -= transfer_amount
                users_table[receiver][0] += transfer_amount
                print(f"{transfer_amount} Transfer successfull and current balance is: {users_table[sender][0]}")
                print()
            else:
                print("Insufficient amount in your account")
        else:
            print("Reciever account not found")
    else:
        print("User not found")

# ministatement function
def mini_statement(account:int):
    print("Mini Statement-Page")
    print("MiniStatement Page development under processing.")
    print()

# Balance Enquiry
def balanceEnquiry(account:int):
    print("Balance Enquiry - Page")
    if account in users_table:
        print(f"Current balance is : {users_table[account][0]}")
        print()
    else:
        print("User not found")
        print()

# Logout function
def logout():
    print("Logged Out Successfully")
    exit()



# main
if __name__ == "__main__":
    print()
    print("Welcome to the Codegnan Bank Application")
    print()
    username = int(input("Enter Your Account Number:"))
    print()
    password = int(input("Enter Your Password:"))
    print()
    login_val = login(username = username,password=password)
    while login_val:
        operations = ("\n 1.Withdraw \n", "2.Deposit \n", "3.Transfer \n",
                       "4.Mini Statement \n", "5. Balance Enquiry \n", "6.Logout \n")
        print(*operations) #*removes () tuple symbol
        choice = int(input("Select your Operation:"))
        print()
        if choice == 1:
            amount = int(input("Enter Withdrawal Amount: "))
            withdrawal(account= username,withdraw_amount=amount)
        elif choice == 2:
            amount = int(input("Enter Deposit Amount: "))
            deposit(account=username,deposit_amount=amount)
        elif choice == 3:
            account = int(input("Enter Receiver Account Number: "))
            amount = int(input("Enter Transfer Amount: "))
            transfer(sender=username,receiver= account ,transfer_amount= amount)
        elif choice == 4:
            mini_statement(account=username)
        elif choice == 5:
            balanceEnquiry(account=username)
        elif choice == 6:
            logout()
        else:
            print("Select Your option Between 1 to 5")