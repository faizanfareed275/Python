print('hellow world')


# Lists, sets, tuples, Dictionary

## Lists: ordered and mutable(changeable) order matters

Products = ["Apple", 25,4, 23.3]
print(Products)

print(Products[0])

Products[0] = 5
print(Products)

Products.append("Apple")
print(Products)

Products.remove(4)
print(Products)

Products.pop()
print(Products)

Products.sort()
print(Products)

Products.insert(6,78)
print(Products)


# Tuples: ordered but immutable(unchangeable)

Colors = ('red', 'green', 32)

# Sets: A set is an unordered collection of unique values. (no duplicates allowed). Duplicate removed automatically
nums = {1, 2, 3, 4, 4, 5}
print(nums)

a = {1, 2, 3}
b = {3, 4, 5}

print(a.union(b))        # all values
print(a.intersection(b)) # common values
print(a.difference(b))   # unique in a


# Dictionary: A dictionary stores data in key-value pairs.

student = {
    "name": "Ali",
    "age": 18,
    "grade": "A"
}

print(student["name"])

student["age"] = 19
student["city"] = "Lahore"

print(student)