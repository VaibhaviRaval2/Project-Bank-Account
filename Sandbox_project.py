import random
class BankAccount(object):
    def __init__(self, name, accountType, balance = 0):
       self.name = name
       self.accountType = accountType
       self.balance = balance

       #generate a unique 6 digit random account number (user Id)
       self.accountNumber = random.randint(100000,999999)

       #file naming format
       self.filename = str(self.accountNumber) + "_" + self.accountType+"_" +self.name + ".txt"

       #create and initialize the statement file
       with open(self.filename, "w") as file:
           file.write(f"Account created for{self.name}.\n")
           file.write(f"Initial Balance:{self.balance}\n")

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            with open(self.filename, "a") as file:
                file.write(f"Deposit: +{amount}. Current Balance: {self.balance}\n")
            print(f"[{self.name}] Sucessfully deposited {amount}.")
    def withdraw(self, amount):
        if amount > self.balance:
            print(f"[{self.name}] Transaction declined: Insufficient funds.")
        elif amount <= 0:
            print("Amount must be greater than Zero")
        else:
            self.balance -=amount
            with open(self.filename, "a") as file:
                file.write(f"withdrawal: -{amount}. Current Balance: {self.balance}\n")
            print(f"[{self.name}]Sucessfully withdrew {amount}.")

    # step 6: Get account balance
    def get_balance(self):
        return self.balance
    
    # step 7 three separate function for retrieving details
    def get_account_number(self):
        return self.accountNumber
    def get_username(self):
        return self.name
    def get_account_type(self):
        return self.accountType

    #step 8 get transaction history by reading the statement file
    def get_transaction_history(self):
        print(f"\n--- printing Statement File: {self.filename} ---")
        try:
            with open(self.filename, "r") as file:
                content = file.read()
                print(content)
        except FileNotFoundError:
            print("Error: Statement file could not be found.")
        print("-" * 40)

# STEP 9 Testing with multiple objects

if __name__ == "__main__":
    # Create the first account
    account1 = BankAccount(" Avani", "chequing", 1000)
    print(f"Created account for {account1.get_username()} with ID {account1.get_account_number()}")    # Create the second account
    account2 = BankAccount(" Sahil", "savings", 2000)
    print(f"Created account for {account2.get_username()} with ID {account2.get_account_number()}")
    
    #apply transactions to Avani's account
    account1.deposit(500)
    account1.withdraw(200)
    account1.withdraw(1400) # should fail due to insufficient funds

    #apply transactions to Sahil's account
    account2.withdraw(500)
    account2.deposit(200)

    #print transcation histories (step 8 verification)
    account1.get_transaction_history()
    account2.get_transaction_history()
    
            
