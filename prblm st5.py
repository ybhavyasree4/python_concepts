#Mobile Recharge System
def recharge(amount):
    if amount >= 500:
        cashback = 50
    elif amount >= 300:
        cashback = 20
    else:
        cashback = 0

    print("Cashback =", cashback)
    print("Final Amount =", amount - cashback)

name = input("Enter Customer Name: ")
amount = int(input("Enter Recharge Amount: "))


recharge(amount)