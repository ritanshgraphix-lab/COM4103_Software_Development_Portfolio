# ---------------------------------------
# Week 7: String Manipulation
# Module: COM4103 Software Development
# ---------------------------------------

# -------- Stage 1: Basic String Changes --------

word = input("Enter a word: ")

print("\n--- Basic String Methods ---")
print("Uppercase:", word.upper())
print("Lowercase:", word.lower())
print("Capitalized:", word.capitalize())
print("Title Case:", word.title())
print("Swap Case:", word.swapcase())
print("Reversed:", word[::-1])
print("Length:", len(word))

if "a" in word.lower():
    print("The letter 'a' is in the word.")
else:
    print("The letter 'a' is NOT in the word.")


# -------- Stage 2: Cleaning & Replacing --------

sample_text = "   Python Programming is FUN   "

print("\n--- Cleaning & Replacing ---")
print("Original:", sample_text)
print("Stripped:", sample_text.strip())
print("Left Stripped:", sample_text.lstrip())
print("Right Stripped:", sample_text.rstrip())
print("Replaced:", sample_text.replace("FUN", "POWERFUL"))
print("Count of 'o':", sample_text.lower().count("o"))

print("Starts with 'Python':", sample_text.strip().startswith("Python"))
print("Ends with 'FUN':", sample_text.strip().endswith("FUN"))


# -------- Stage 3: Splitting & Joining --------

csv_data = "red,blue,green,yellow"

print("\n--- Splitting & Joining ---")
split_colors = csv_data.split(",")
print("Split list:", split_colors)

joined_colors = "-".join(split_colors)
print("Joined string:", joined_colors)

number = "42"
print("Zero filled number:", number.zfill(5))


# -------- Stage 4: Mini Word Puzzle Game --------

print("\n--- Mini Word Puzzle ---")

secret_word = "python"
attempts = 3

while attempts > 0:
    guess = input("Guess the secret word: ").lower()

    if guess == secret_word:
        print("Correct! You guessed the word.")
        break
    else:
        attempts -= 1
        print("Incorrect. Attempts left:", attempts)

if attempts == 0:
    print("Game over! The secret word was:", secret_word)
