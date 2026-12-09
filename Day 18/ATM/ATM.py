import Bank

balance_after_withdraw = Bank.withdraw(4000)
print(balance_after_withdraw)
balance_after_deposit = Bank.deposit(5000)
print(balance_after_withdraw)
balance_checking = Bank.balance_check()
print(f"balance:",balance_checking)