# ---------------------------------------
# Week 9: Treasure Hunt Game
# Module: COM4103 Software Development
# ---------------------------------------

print("=== Welcome to the Treasure Hunt Game ===")
print("Find the hidden treasure by guessing its position.")
print("You have limited attempts. Good luck!\n")

# Treasure location (hidden from user)
treasure_x = 3
treasure_y = 2

# Game settings
max_attempts = 5
attempts = 0
found = False

# Game loop
while attempts < max_attempts:
    print("Attempt", attempts + 1, "of", max_attempts)

    # Input validation
    x_input = input("Enter X coordinate (0–4): ")
    y_input = input("Enter Y coordinate (0–4): ")

    if not x_input.isdigit() or not y_input.isdigit():
        print("Invalid input. Please enter numbers only.\n")
        continue

    player_x = int(x_input)
    player_y = int(y_input)

    if player_x < 0 or player_x > 4 or player_y < 0 or player_y > 4:
        print("Coordinates out of range. Try again.\n")
        continue

    attempts += 1

    # Checking for treasure
    if player_x == treasure_x and player_y == treasure_y:
        print("\n🎉 Congratulations! You found the treasure!")
        found = True
        break
    else:
        print("No treasure here. Try again.\n")

# End of game result
if not found:
    print("💀 Game over! You ran out of attempts.")
    print("The treasure was at location:", treasure_x, ",", treasure_y)
