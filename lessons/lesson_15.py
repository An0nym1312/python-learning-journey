# Lesson 14 - Modifying Lists

# - - - 1. Modifying existing list elements

devices = ["Router", "Switch", "Firewall"]

print("Original list:")
print(devices)

# Replace existing elements without changing the list length
devices[1] = "Core-Switch"
devices[-1] = "Next-Gen Firewall"

print("Modified list:")
print(devices)
print("List length:", len(devices))

print()


# - - - 2. Adding new list elements

servers = ["Web01", "DB01"]

print("Original list:")
print(servers)

# Append new elements to the end of the list
servers.append("Backup01")
servers.append("Mail01")

print("Extended list:")
print(servers)
print("List length:", len(servers))

print()


# - - - 3. Removing list elements

devices = ["Router", "Switch", "Firewall"]

print("Original list:")
print(devices)

# Remove an element by its value, not its index
devices.remove("Switch")

print("Modified list:")
print(devices)
print("List length:", len(devices))

# Removing a value that does not exist causes a ValueError.
# If a value occurs multiple times, only the first occurrence
# is removed.

print()


# ==========================================
# REVIEW - AUGMENTED ASSIGNMENT OPERATORS
# ==========================================

number = 10

# Addition
number += 5
print("Addition:", number)

# Multiplication
number *= 2
print("Multiplication:", number)

# Subtraction
number -= 10
print("Subtraction:", number)

# Division always produces a float
number /= 4
print("Division:", number)
print("Data type:", type(number))

print()


# - - - Difference between += and =+

number = 10

number += 5
print("Incremented value:", number)

number =+ 5
print("Assigned positive value:", number)

number =- 5
print("Assigned negative value:", number)


# ==========================================
# LESSON SUMMARY
# ==========================================

# Lists are mutable.
# Existing elements can be replaced using their index.
# Replacing an element does not change the list length.
# append() adds an element to the end of a list.
# remove() removes the first occurrence of a given value.
# List indices are adjusted after removing an element.
# len() returns the current number of elements.
#
# Augmented assignment operators:
# +=  Addition
# -=  Subtraction
# *=  Multiplication
# /=  Division
#
# += 5 increases the current value by 5.
# =+ 5 assigns the positive value 5.
# =- 5 assigns the negative value -5.
#
# Python executes instructions sequentially.
# Each operation uses the current variable value.