a = 10 # Integer

b=25.75 # Float

c ="bhavya" #String

d=True # Boolean

print(type(a))
print(type(b))
print(type(c))
print(type(d))

#list
x = [10, 20, 30, 40] 
print(x[0])

#Adding Element
x.append(50)
print(x)

#tuples
names = ("a", "b", "c")

print(names[1])
  
#Dictionary
st = {      
    "id": 1,
    "name": "Bhavya",
    "course": "B.Tech"
}

print(st["name"])

#Adding new key
st["age"] = 20
print(st)

#Set
s = {1, 2, 3, 4, 5}
print(s)

#Adding new element
s.add(6)
print(s)