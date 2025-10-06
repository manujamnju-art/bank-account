
initial_balance = float(input("Enter Initial Balance: "))
deposit = float(input("Enter Deposit Amount: "))

balance_after_deposit = initial_balance + deposit
print("Initial Balance:", initial_balance)
print("Deposit:", deposit)
print("New Balance after deposit:", balance_after_deposit)

withdraw = float(input("Enter Withdrawal Amount: "))

if withdraw <= balance_after_deposit:
    new_balance = balance_after_deposit - withdraw
    print("Amount Withdrawn:", withdraw)
    print("New Balance after withdrawal:", new_balance)
else:
    print("Insufficient balance!")