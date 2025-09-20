# operations menu
operations = [
    "1. Balance Enquiry",
    "2. Withdrawal",
    "3. Deposit",
    "4. Transfer",
    "5. Mini Statement",
    "6. Logout"
]

# Account table
account_table = {
    12345: "abcd",
    12346: "abce"
}

# User table (name, email, balance, transactions)
user_table = {
    12345: ["sahithi", 'sahithia55@gmail.com', 4000, []],
    12346: ["lakshmi sahithi", 'lakshmisahithiakkireddi@gmail.com', 2000, []]
}

# login function
def login(account:int, password:str):
    if account in account_table:
        if password == account_table[account]:
            print("User successfully logged in.")
            return True
        else:
            print("Please check your login credentials.")
    else:
        print("User not found.")
    return False


# balance function
def balance(account:int):
    if account in user_table:
        curr_amount = user_table[account][2]
        return f"Current balance is: {curr_amount}"
    return "User not found"


# withdrawal function
def withdraw(account:int, amount:int):
    if account in user_table:
        curr_amount = user_table[account][2]
        if curr_amount >= amount:
            user_table[account][2] -= amount
            user_table[account][3].append(f"Withdrawn {amount}")
            return f"Withdrawal successful. Current balance: {user_table[account][2]}"
        else:
            return "Insufficient funds"
    return "User not found"


# deposit function
def deposit(account:int, amount:int):
    if account in user_table:
        user_table[account][2] += amount
        user_table[account][3].append(f"Deposited {amount}")
        return f"Deposit successful. Current balance: {user_table[account][2]}"
    return "User not found"


# transfer function
def transfer(account:int, to_account:int, amount:int):
    if account in user_table and to_account in user_table:
        curr_amount = user_table[account][2]
        if curr_amount >= amount:
            user_table[account][2] -= amount
            user_table[to_account][2] += amount
            user_table[account][3].append(f"Transferred {amount} to {to_account}")
            user_table[to_account][3].append(f"Received {amount} from {account}")
            return f"Transfer successful. Current balance: {user_table[account][2]}"
        else:
            return "Insufficient funds"
    return "Invalid account details"


# mini statement function
def ministatement(account:int):
    if account in user_table:
        transactions = user_table[account][3][-5:]  # last 5 transactions
        return "\n".join(transactions) if transactions else "No recent transactions."
    return "User not found"


# logout function
def logout():
    print("User successfully logged out.")
    exit()


# main
if __name__=="__main__":
    print("Welcome to Codegnan ATM")
    account_no = int(input("Please enter your account number: "))
    password = input("Please enter your password: ")
    login_val = login(account=account_no, password=password)

    while login_val:
        print("\n".join(operations))
        choice = int(input("Please select your operation: "))
        
        if choice == 1:
            print(balance(account=account_no))
        elif choice == 2:
            amount = int(input("Enter withdrawal amount: "))
            print(withdraw(account=account_no, amount=amount))
        elif choice == 3:
            deposit_amount = int(input("Enter deposit amount: "))
            print(deposit(account=account_no, amount=deposit_amount))
        elif choice == 4:
            receiver_acc = int(input("Enter receiver account: "))
            transfer_amount = int(input("Enter transfer amount: "))   
            print(transfer(account=account_no, to_account=receiver_acc, amount=transfer_amount))  
        elif choice == 5:
            print(ministatement(account=account_no))       
        elif choice == 6:
            logout()
        else:
            print("Please select a valid operation.")
