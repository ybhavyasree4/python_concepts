#IF STATEMENT
age = 20

if age >= 18:
    print("Adult")

#IF ELSE STATEMENT
age = 15

if age >= 18:
    print("Adult")
else:
    print("Not an adult")

#IF ELIF ELSE STATEMENT
marks = 85

if marks >= 90:
    print("Grade A")
elif marks >= 80:
    print("Grade B")
else:
    print("Grade C")

#NESTED IF STATEMENT
age = 25
salary = 30000

if age >= 18:
    if salary >= 25000:
        print("Eligible for Loan")