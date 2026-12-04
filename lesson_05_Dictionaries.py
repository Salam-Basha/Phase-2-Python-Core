# =======================================
# Lesson 05: Dictionaries
# =======================================


#Exercise 1: Create a Dictionary

d = {
    "name":"salam",
    "age":18,
    "branch":"CSE",
    "college":"RGM"
}

print(d)


#Exercise 2: Accessing Values

student = {
    "name": "Alex",
    "age": 20,
    "branch": "CSE"
}

print(student.get("name"))
print(student.get("branch"))


#Exercise 3: Add and Update

car = {
    "brand": "BMW",
    "model": "M4"
}

car["colour"] = "black"
print(car)

car.update({"model" : "M5"})
print(car)


#Exercise 4: Removing Elements

mobile = {
    "brand": "Samsung",
    "price": 50000,
    "color": "Black"
}

mobile.pop("price")
print(mobile)


#Exercise 5: Dictionary Methods

person = {
    "name": "John",
    "age": 22,
    "city": "Delhi"
}

print(person.keys())
print(person.values())
print(person.items())


#Challenge 🎯 — Student Marks Management

#Print the student's name.
#Print Python marks.
#Calculate total marks.
#Calculate average marks.
#Add a new subject "Physics": 88.
#Print the updated dictionary.


student = {
    "name": "Salam",
    "Python": 90,
    "Java": 85,
    "Maths": 95
}

print(student["name"])
print(student["Python"])

total = sum([student["Python"],
             student["Java"],
             student["Maths"]
             ])

print(total)

avg = total/3
print(avg)

student["Physics"] = 88
print(student)


