# ---------------------------------------
# Week 6: Mastering Python Lists
# Module: COM4103 Software Development
# ---------------------------------------

# --- Part 1: Creating and Displaying Lists ---

students = ["Amir", "Sarah", "Tom", "Aisha", "Leo"]

print("Original student list:")
print(students)
print()

# --- Part 2: Modifying the List ---

# Adding new students
students.append("Daniel")
students.append("Zara")

# Removing a student who has left
students.remove("Tom")

# Inserting a student at the beginning
students.insert(0, "Noah")

print("Updated student list:")
print(students)
print()

# --- Part 3: Sorting and Formatting Output ---

students.sort()

# Creating a readable sentence output
student_sentence = ", ".join(students)
print("Current students:", student_sentence)
print()

# --- Part 4: Iterating Through the List ---

print("Student name lengths:")
for student in students:
    print(student, "has", len(student), "characters")

print()

# --- Part 5: Extension Task (1st-class booster) ---

# List of cities (extension example)
cities = ["Leeds", "London", "Manchester", "Birmingham", "York", "Sheffield", "Oxford", "Cambridge"]

# User interaction
new_city = input("Enter a city to add: ")
cities.append(new_city)

remove_city = input("Enter a city to remove: ")
if remove_city in cities:
    cities.remove(remove_city)
else:
    print("City not found in the list.")

cities.sort()

print("Updated city list:")
print(", ".join(cities))
