#import bank account
from bank_account import BankAccount

#creating a bank account object
account1 = BankAccount("123454", 10000)
print(account1)

#deposit money into the account
account1.deposit(5000)
print(account1)

#----------------------------------------------

account2 = BankAccount("905623", 500)
print(account2)

account2.deposit(200)
print(account2)