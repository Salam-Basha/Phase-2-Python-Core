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