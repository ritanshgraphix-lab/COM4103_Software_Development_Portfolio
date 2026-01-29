# ---------------------------------------
# Week 5: For Loops, Debugging & Shapes
# Module: COM4103 Software Development
# ---------------------------------------

# -------- Part 1: Password Protection --------

correct_password = "password123"
max_attempts = 3

print("=== Secure Login System ===")

for attempt in range(1, max_attempts + 1):
    user_password = input("Enter password: ")

    if user_password == correct_password:
        print("Login successful.\n")
        break
    else:
        remaining_attempts = max_attempts - attempt
        if remaining_attempts == 0:
            print("You are locked out. Please contact the administrator.\n")
        else:
            print("Incorrect password. Attempts left:", remaining_attempts)
else:
    # This runs only if the loop was NOT broken
    pass


# -------- Part 2: Nested For Loops (Shapes) --------

print("=== Shape 1: 10 X's in a row ===")
for i in range(10):
    print("X", end="")
print("\n")

print("=== Shape 2: 10 x 10 Box ===")
for row in range(10):
    for col in range(10):
        print("X", end="")
    print()
print()

print("=== Shape 3: 10 High, 5 Wide Box ===")
for row in range(10):
    for col in range(5):
        print("X", end="")
    print()
print()

print("=== Shape 4: L Shape ===")
# Vertical part
for row in range(10):
    for col in range(5):
        print("X", end="")
    print()

# Horizontal part
for row in range(4):
    for col in range(15):
        print("X", end="")
    print()
print()

print("=== Shape 5: T Shape ===")
# Top bar
for row in range(4):
    for col in range(15):
        print("X", end="")
    print()

# Vertical stem (shifted right)
for row in range(10):
    print(" " * 5, end="")
    for col in range(5):
        print("X", end="")
    print()
