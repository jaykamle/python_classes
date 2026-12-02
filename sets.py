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



#set operations

#exxample

a ={1,2,3}
b ={3,4,5}

print(a|b)#union| sare unique elements of unit kar deta hei
print(a&b)#intersectioon common element ko leta he bas
print(a-b)#difference differece a mei hai but B me nahi
print(a^b)#synmatric  common hata ke baki sab

a ={1,2,3,4,5,6}
b ={5,6,7,8,9,10,11}

print(a-b)

#4.cheack method

a ={4,5}
b ={1,3}
c ={4,5}

print(a.issubset(b))
print(b.issuperset(a))
print(a.isdisjoint(c))

#real life student example

python_students ={"rahul","amit","neha"}
java_students ={"amit","riya","neha"}

print("common students:", python_students.intersection(java_students))


#important concepts
#.duplicaate remove automatically

s={1,1,2,2,3}
print(s)

#2. order fixed nahi hota 

s ={3,1,2}
print(s)

#3. no indexing

s ={10,20,30}
print(s[0])


#practice programs
#1. remove duplicates

nums =[1,2,2,3,4,4]

print(set(nums))

#2.common values
a ={1,2,3}
b ={2,3,4}

print(a&b)

#3. unique students

students1 =["amit","rahul","amit","neha"]

unique_students =set(students1)

print(unique_students)
