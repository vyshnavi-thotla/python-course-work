balance = 10000
def withdraw(amount):
   global balance
   if amount<balance:
      balance = balance-amount
      return f"{amount}withdraw, balance in your account{balance}"
   
def deposit(amount):
   global balance
   if amount<0:
      return "deposit can't be possible using negative amount"
   balance = balance+amount
   return f"{amount}deposit, current balance in your account{balance}"    

def balance_check():
   return balance 

def change_pin(card_no,pin):
   if card_no == 123987654123 and pin == 6789:
      pin = int(input())
      return pin
   return "please enter valid credentials"
   