# =========================================
# LESSON 04: SETS
# =========================================

# Create       -> a = {10, 20, 30}
# Empty set    -> a = set()
# Add          -> a.add(40)
# Update       -> a.update([40, 50])
# Remove       -> a.remove(10)
# Discard      -> a.discard(20)
# Pop          -> a.pop()
# Clear        -> a.clear()
# Copy         -> a.copy()
# Length       -> len(a)
# Membership   -> 10 in a

# SET OPERATIONS
# Union        -> A | B
# Intersection -> A & B
# Difference   -> A - B
# Symmetric    -> A ^ B


# =========================================
# EXERCISES
# =========================================

# Exercise 1: Create a Set

n = {10, 20, 30, 10, 20, 40}
print(n)

# Output: {10, 20, 30, 40}


# Exercise 2: Add Elements

fruits = {"Apple", "Banana"}

fruits.add("Mango")
fruits.update(["Orange", "Grapes"])

print(fruits)


# Exercise 3: Remove Elements

numbers = {10, 20, 30, 40, 50}

numbers.remove(20)
numbers.discard(40)

print(numbers)

# Output: {10, 30, 50}


# Exercise 4: Set Operations

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a | b)  # Union: {1, 2, 3, 4, 5, 6}
print(a & b)  # Intersection: {3, 4}
print(a - b)  # Difference: {1, 2}
print(a ^ b)  # Symmetric: {1, 2, 5, 6}


# Exercise 5: Membership

languages = {"Python", "Java", "C++"}

print("Python" in languages)      # True
print("JavaScript" in languages)  # False


# =========================================
# CHALLENGE: REMOVE DUPLICATES
# =========================================

numbers = [10, 20, 10, 30, 20, 40, 30, 50]

unique_numbers = set(numbers)
print(unique_numbers)

final_list = list(unique_numbers)
print(final_list)

# Output contains only unique numbers.


# =========================================
# EXTRA EXAMPLE: SET METHODS
# =========================================

A = {10, 20, 30}

print(len(A))       # 3
print(20 in A)      # True

B = A.copy()
B.add(40)

print(A)            # {10, 20, 30}
print(B)            # {10, 20, 30, 40}


# =========================================
# COMMON MISTAKES
# =========================================

# 1. {} creates an empty dictionary.
#    Use set() for an empty set.

# 2. Sets automatically remove duplicates.

# 3. Sets are unordered; don't depend on order.

# 4. Sets don't support indexing or slicing.

# 5. remove() raises KeyError if element is missing.
#    discard() does not raise an error.

# 6. pop() removes an arbitrary element.

# 7. Sets cannot contain mutable elements
#    like lists or dictionaries.

