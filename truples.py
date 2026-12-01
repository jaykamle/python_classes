#tuple creation

#example

t1 =(1,2,3)
t2 =1,2,3

print(t1)
print(t2)

#single value tuple(inmp0)
t =(5,)
print(t)

#tuple features

#example

data =(10,"python",True)

print(data)

#3.TUPLE INDEXXING
#example'

t =(10,20,30)

print(t[0])
print(t[-1])

#4.TUPLE IMUTABILITY -in can not be changed

t =(1,2,3)
t[0] =10

#5.TUPLE METHODS (ONLH 2 METHODS)[count() && index[]]

t =(10,20,30,20)

print(t.count(20))
print(t.index(30))


#6. tuple unpacking- tupple values ko variables me todta hei

data =(10,20)

a,b =data

print(a)
print(b)


#MULTIPLE EXAMPLE

students =("rahul",21,"bhopal")

name,age,city =students

print(name)
print(age)
print(city)


#COMPLETE CLASS EXXAMPLE

student =("rahul",21,"bhopal")

name,age,city =student

print(f"name: {name}")
print(f"age: {age}")
print(f"city: {city}")

student =("jay",22,"Bhopal")
name,age,city =student

print(f"name: {name}")
print(f"age: {age}")
print(f"city: {city}")
