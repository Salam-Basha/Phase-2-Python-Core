# =======================================
# LESSON 05: DICTIONARIES
# =======================================

# Create dictionary:
# student = {"name": "Salam", "age": 18}

# Access values:
# student["name"]
# student.get("name")

# Add / Update:
# student["city"] = "Nandyal"
# student.update({"age": 19})

# Remove:
# student.pop("age")
# student.popitem()
# student.clear()

# Dictionary methods:
# student.keys()
# student.values()
# student.items()
# student.copy()

# Loop:
# for key in student:
#     print(key)
#
# for value in student.values():
#     print(value)
#
# for key, value in student.items():
#     print(key, value)

# Membership:
# "name" in student

# Nested dictionary:
# students["student1"]["name"]


# =======================================
# EXERCISE 1: CREATE A DICTIONARY
# =======================================

d = {
    "name": "Salam",
    "age": 18,
    "branch": "CSE",
    "college": "RGM"
}

print(d)


# =======================================
# EXERCISE 2: ACCESSING VALUES
# =======================================

student = {
    "name": "Salam",
    "age": 18,
    "branch": "CSE"
}

print(student.get("name"))
print(student.get("branch"))


# =======================================
# EXERCISE 3: ADD AND UPDATE
# =======================================

car = {
    "brand": "BMW",
    "model": "M4"
}

car["color"] = "Black"
car.update({"model": "M5"})

print(car)


# =======================================
# EXERCISE 4: REMOVING ELEMENTS
# =======================================

mobile = {
    "brand": "Samsung",
    "price": 50000,
    "color": "Black"
}

mobile.pop("price")
print(mobile)


# =======================================
# EXERCISE 5: DICTIONARY METHODS
# =======================================

person = {
    "name": "Salam",
    "age": 18,
    "city": "Nyd"
}

print(person.keys())
print(person.values())
print(person.items())


# =======================================
# CHALLENGE: STUDENT MARKS MANAGEMENT
# =======================================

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

# Print name and Python marks
print(student["name"])
print(student["Python"])

# Calculate total
total = sum([
    student["Python"],
    student["Java"],
    student["Maths"]
])

print("Total:", total)

# Calculate average
average = total / 3
print("Average:", average)

# Add new subject
student["Physics"] = 88

# Print updated dictionary
print(student)


# =======================================
# EXTRA PRACTICE: LOOPING
# =======================================

student = {
    "name": "Salam",
    "age": 18,
    "branch": "CSE"
}

# Print keys
for key in student:
    print(key)

# Print values
for value in student.values():
    print(value)

# Print keys and values
for key, value in student.items():
    print(key, ":", value)


# =======================================
# COMMON MISTAKES
# =======================================

# 1. Dictionaries use keys, not indexes.
#    student["name"]  CORRECT
#    student[0]       WRONG (unless 0 is a key)

# 2. Duplicate keys are not allowed.
#    The latest value replaces the previous one.

# 3. get() returns None for a missing key by default.
#    student.get("city")

# 4. "name" in student checks keys, not values.

# 5. pop() removes using a key.
#    student.pop("age")

# 6. items() returns key-value pairs.
#    student.items()

# 7. Dictionary keys must be unique and hashable.


