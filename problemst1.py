#Student Grade

def grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    else:
        return "F"
name=input("Enter name")
tot=0;
for i in range(5):
    mar=int(input("Enter marks"))
    tot+=mar
avg=tot/5

print("\nStudent Name:", name)
print("Total:", tot)
print("Average:", avg)
print("Grade:", grade(avg))