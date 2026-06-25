#ATM Withdrawal Simulator

def withdraw(balance, amount):
    if amount <= 0:
        print("Enter a  amount")
    elif amount > balance:
        print("Insufficient balance")
    else:
        balance = balance - amount
        print("WithdrawSuccessful")
        print("Remaining Balance:", balance)

    return balance

balance = 50000

while True:
    amount = int(input("Enter withdrawal amount: "))   
    balance = withdraw(balance, amount)
    choice = input("Do you want to continue? (yes/no): ")

    if choice == "no":
        break

print("Final Balance:", balance)