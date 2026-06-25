# Employee Attendance and Salary 

def salary(days):
    basic = days * 1000

    if days >= 28:
        bonus = 3000
    elif days >= 20:
        bonus = 1000
    else:
        bonus = 0

    print("Basic Salary =", basic)
    print("Bonus =", bonus)
    print("Final Salary =", basic + bonus)

name = input("Enter Employee Name: ")
days = int(input("Enter Days Worked: "))

salary(days)