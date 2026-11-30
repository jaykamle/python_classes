# listing

#example 1
nums =[1,2,3]
students =["amit","rahul","neha"]

print(nums)
print(students)

#2.list indexing

nums =[1,2,3,4,5]

print(nums[0])
print(nums[3])

# negative indexing

nums =[1,2,3,4]

print(nums[-1])

#3.list methods

#1.ADD(insert) methods
#append
a =[1,2]; 
a.append(3); 
print(a)

#extend()
a=[1,2]; 
a.extend([3,4]); 
print(a)

#insert
a=[1,2]; 
a.insert(1,5); 
print(a)

#remove(delet) methods

a =[1,2,3]; 
a.remove(2); 
print(a)

#pop- index se remove karta hai 
a =[1,2,3]; 
a.pop(1); 
print(a)

#clear()- puri llist emty karta hai

a=[1,2]; 
a.clear(); 
print(a)

#del -index delet karta hai

a =[1,2,3,4]; 
del a[1]; 
print(a)

#index() - value ka index batata hai

print([1,2,3].index(2))

# COUNT()-KITNI BAR VALUE AAYI HAI

print([1,2,2,3].count(2))

# shorting & reverse

#sort()- sccending order

a =[3,1,2]; 
a.sort(); 
print(a)

#sort(reverse=true)- decending order

a=[3,1,2]; 
a.sort(reverse=True); 
print(a)

#reverse()-list reverse karta hai

a=[1,2,3]; 
a.reverse(); 
print(a)

#copy methods
a=[1,2]; 
b=a.copy(); 
print(b)

#lis()

a=[1,2]; 
b=list(a); 
print(b)

#COMPELETE COMBINED EXAMPLE

numbers=[10,20,30]

numbers.append(40)
numbers.insert(1,15)
numbers.remove(20)
numbers.sort()

print(numbers)

#real-life example

students =[]

students.append("rahul")
students.append("amit")
students.append("neha")

print(students)

#IMPORTENT CONCEPTS

# 1.LIST MUTABLE HOTI HAI

a =[1,2,3]
a[0]=10

print(a)

#append() vs extend()
a=[1,2]
a.append([3,4])
print(a)
#it is worng iof i want to add list like that

#right method is extend() to add list  like thet[3,4]

a=[1,2]
a.extend([3,4])
print(a)


