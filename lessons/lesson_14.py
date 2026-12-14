
# ==========================================
# Lesson 14 - Introduction to Lists
# ==========================================

# - - - Creating a list
# A list stores multiple values in one variable.

servers = ["Webserver", "Datenbankserver", "Backupserver"]

print(servers)
print(type(servers))


# - - - Accessing list elements
# Python starts counting indices at 0.

servers = ["Webserver", "Datenbankserver", "Backupserver"]

print(servers[0])
print(servers[1])
print(servers[2])


# - - - Lists with different data types
# A list can contain elements of different data types.

server = ["Webserver", 16, 75.5, True]

print(server)
print(type(server))

print(type(server[0]))
print(type(server[1]))
print(type(server[2]))
print(type(server[3]))


# - - - Length of a list
# len() returns the number of elements in a list.

devices = ["Router", "Switch", "Firewall"]

print(len(devices))


# - - - Index boundaries
# Accessing a non-existing index causes an IndexError.

server = ["Backupserver", 32, 85.5, False]

print(server[0])
print(server[3])

# print(server[4])  # IndexError

# - - - Negative indexing
# Negative indices allow access from the end of a list.

devices = ["Router", "Switch", "Firewall", "Access Point"]

print(devices[-1])
print(devices[-2])
print(devices[-3])
print(devices[-4])

# ==========================================
# SUMMARY
# ==========================================

# Lists are created using square brackets [].
# List elements are separated by commas.
# Lists are ordered and mutable.
# Lists can contain different data types.
# The first element has index 0.
# len() returns the number of elements.
# The last valid non-negative index is len(list) - 1
# for a non-empty list.
# Invalid indices cause an IndexError.
# Negative indices allow access from the end.
# Index -1 refers to the last element.
# Index -len(list) refers to the first element
# of a non-empty list.