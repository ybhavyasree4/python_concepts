# Online Shopping Cart

def bill(total):
    if total > 10000:
        total *= 0.75
    elif total > 5000:
        total *= 0.85

    return total


total = 0

n = int(input("Enter number of products: "))

for i in range(n):
    name = input("Enter  name: ")
    price = int(input("Enter price: "))
    total +=  price

print("Total Bill:", total)
print("Final Amount:", bill(total))

