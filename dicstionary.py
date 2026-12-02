#example

students ={"name": "amit","age":20}

print(students)

#example

data ={"name":"amit","course": "python", "active": True}

print(data)

#2.VALUE ACCESS USING KEY

#example

student ={"name": "amit","age": 20}

print(student["name"])
print(student["age"])

# safe access using get()

student2 ={"name": "amit","age": 20}

print(student2.get("city"))

#3.dictionary methods 

#keys( method)

student ={"name": "amit","age": 20}

print(student.keys())

#values() method

student3 ={"name": "amit","age":20}

print(student3.values())

#items(  method)
#example

students1 ={"name": "amit","age": 20}

print(students1.items())

#4.loop with dictionary

student ={"name": "amit","age": 20,"city": "bhopal", "class": "MBA"}

for key,value in student.items():
    print(key,"=", value)

#5. add/update ditionary data

#add new key
#example

student ={"name": "amit", "age": 20}

student["city"] ="bhopal"

print(student)

#update eixting value

#example

student ={"name": "amit", "age": 20}

student["age"] =21
student["name"] ="jay"
print(student)

#update( method
#exaople)

student ={"name": "rahul","age":20}

student.update({"age":21,"city": "bhopal"})
print(student)

#setdefaalut( method)

student ={"name": "jay","age":22}

print(student.setdefault("city","bhopal"))

print(student)


