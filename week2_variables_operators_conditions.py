# ---------------------------------------
# Week 2: Variables, Operators & Conditions
# Module: COM4103 Software Development
# ---------------------------------------

# --- Part 1: Variables and Arithmetic ---

# Declaring variables with clear names
item_price = float(input("Enter the item price (£): "))
tax_rate = 0.20  # 20% VAT

# Calculating tax and total price
tax_amount = item_price * tax_rate
total_price = item_price + tax_amount

print("\n--- Price Breakdown ---")
print("Item price: £", item_price)
print("Tax amount (20%): £", round(tax_amount, 2))
print("Total price: £", round(total_price, 2))

# --- Part 2: Multiple Items Calculation ---

# Asking user how many items they want
number_of_items = int(input("\nHow many items do you want to buy? "))

# Calculating final cost
final_cost = total_price * number_of_items

print("The price for", number_of_items, "items is £", round(final_cost, 2))


# --- Part 3: Conditions (If / Else) ---

# Asking user for their year of birth
year_of_birth = int(input("\nEnter the year you were born: "))

# Checking leap year
if year_of_birth % 4 == 0:
    print("You were born in a leap year.")
else:
    print("You were not born in a leap year.")

# Comparing birth year with programmer's birth year
my_birth_year = 2003  # example value

if year_of_birth == my_birth_year:
    print("You were born in the same year as me!")
elif year_of_birth < my_birth_year:
    print("You are older than me.")
else:
    print("You are younger than me.")