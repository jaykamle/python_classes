#SET CREATION

#EXAMPLE -set duplicate value automatically remove ho jaati hai


s ={1,2,3,3}

print(s)

#emty set(importent)

s =set()
print(s)

#SET FEATURES

#EXAMPLE

data ={10,"python",True}
print(data)

#example

nums =[1,2,2,3]

unique =set(nums)

print(unique)

#4.unique values
#example

nums =[1,2,2,3,4,4,4]

unique_nums =set(nums)

print(unique_nums)

# 5.SET METHODS 
#1.ADD/UPDATE METHODS

#EXAMPLE

s ={1,2}

s.add(3) #usedd to add one item
print(s)

s.update([4,5]) #update is used to add multiple items
print(s)

#2.REMOVE METHOODS-REMOVE,DISCARD,POP,CLEAR

#example

s={1,2,3}

s.discard(3) #safe hota hai 
print(s)
s.remove(2) #tab use karo jab value pakka  present ho
print(s)

#POP() EXAMPLE rendom element remove karta hai

s1={15,20,30}

item =s1.pop()

print("removed:", item)
print("remaining:", s1)

#clear() example

s2={1,2,3}

s2.clear()

print(s2)






