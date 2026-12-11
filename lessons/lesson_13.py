# Lesson 13 - Clean Code and Comments

# --- Program header ---

print("S E R V E R  M O N I T O R")

# --- User input ---

server_count = int(input("Anzahl der Server: "))

# --- Initialization ---

checked_count = 0
error_detected = False

# --- Server monitoring ---

for i in range(server_count):
    print("Server", i + 1)
    status = input("Status: ")
    checked_count += 1

    # Stop monitoring immediately if a server fails.
    if status == "Fehler":
        error_detected = True
        break

# --- Results ---

print("Überprüfte Server:", checked_count)

if not error_detected:
    print("Überwachung erfolgreich")
else:
    print("Überwachung fehlgeschlagen")

# --- Program completion ---

print("Überwachung abgeschlossen")

# ==========================================
# PEP 8 - Python Style Guide
# ==========================================

# 1. Variable names
# Use descriptive variable names in snake_case.
# Example: server_count, error_detected

# 2. Indentation
# Use four spaces per indentation level.

# 3. Whitespace
# Use spaces around assignment and comparison operators.
# Example: count = 5, count >= 3
# Use a space after commas.
# Example: print("Server", count)
# Avoid spaces before function parentheses.
# Example: print("Hello") instead of print ("Hello")

# 4. Boolean values
# Avoid unnecessary comparisons with True or False.
# Example: if check_successful:
# Example: if not check_successful:

# 5. Comments
# Write meaningful and understandable comments.
# Explain why something happens, not just what happens.
# Keep comments up to date when changing code.

# 6. Code structure
# Separate logical sections with blank lines.
# Group related instructions and variables.

# 7. Line length
# PEP 8 recommends a maximum of 79 characters per line.

# ==========================================
# Additional Clean Code Principles
# ==========================================

# Avoid redundant instructions.
# Keep variable names consistent.
# Make code easy to read, understand and maintain.
# Refactoring improves code without changing its behavior.
