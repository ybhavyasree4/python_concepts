# FOR LOOP
for i in range(5):
    print(i)

for i in range(2, 10):
    print(i)

#LOOP THROUGH A TUPLE
x=(1,2,3)
for x in x:
    print(x)      

#LOOP THROUGH A LIST
x=[1,2,3]
for x in x:
    print(x)   

#LOOP THROUGH A DICTIONARY
d = {
    "a":1, 
    "b":2, 
    "c":3
    }
for key in d:
    print(key, d[key])

# LOOP THROUGH A STRING
for ch in "Bhavya":
    print(ch)

# WHILE LOOP
i=0
while i<5:
    print(i)
    i+=1    

#Multiplication of a number
num = 5
i = 1   
while i <= 10:
    print(num*i)
    i += 1

#BREAK STATEMENT
for i in range(10):
    if i==5:
        break
    print(i)

#CONTINUE STATEMENT
for i in range(10):
    if i==5:
        continue
    print(i)