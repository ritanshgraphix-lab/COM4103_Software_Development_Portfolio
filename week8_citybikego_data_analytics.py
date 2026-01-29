# ---------------------------------------
# Week 8: CityBikeGo Data Analytics
# Module: COM4103 Software Development
# ---------------------------------------

# -------- Part 1: Customer Analysis Using Sets --------

customer_list_month_one = ["Ali", "Ben", "Ali", "Dana", "Cara", "Ben"]
customer_list_month_two = ["Ali", "Ella", "Ben", "Frank", "Cara", "Ben"]

# Converting lists to sets to remove duplicates
customers_month_one = set(customer_list_month_one)
customers_month_two = set(customer_list_month_two)

print("Unique customers (Month 1):", customers_month_one)
print("Unique customers (Month 2):", customers_month_two)
print()

# Set operations
regular_customers = customers_month_one.intersection(customers_month_two)
new_customers = customers_month_two.difference(customers_month_one)
inactive_customers = customers_month_one.difference(customers_month_two)

print("Regular customers:", regular_customers)
print("New customers:", new_customers)
print("Inactive customers:", inactive_customers)
print()


# -------- Part 2: Booking Records Using Tuples --------

booking_data = [
    ("Ali", "StationA", "Weekday", 2),
    ("Ben", "StationB", "Weekend", 1),
    ("Ali", "StationA", "Weekday", 3),
    ("Cara", "StationC", "Weekday", 2),
    ("Ella", "StationB", "Weekend", 2)
]

print("Booking records:")
for booking in booking_data:
    customer, station, day_type, duration = booking
    print(customer, "used", station, "for", duration, "hours on a", day_type)
print()


# -------- Part 3: Dictionary for Customer Hours --------

customer_hours = {}

for booking in booking_data:
    customer = booking[0]
    duration = booking[3]

    # Using dictionary aggregation
    if customer in customer_hours:
        customer_hours[customer] += duration
    else:
        customer_hours[customer] = duration

print("Total hours cycled by each customer:")
for customer, hours in customer_hours.items():
    print(customer, ":", hours, "hours")
print()


# -------- Part 4: Dictionary for Station Activity --------

station_activity = {}

for booking in booking_data:
    station = booking[1]

    if station in station_activity:
        station_activity[station] += 1
    else:
        station_activity[station] = 1

print("Station activity summary:")
for station, count in station_activity.items():
    print(station, ":", count, "bookings")
print()

# Finding busiest station
busiest_station = max(station_activity, key=station_activity.get)
print("Busiest station:", busiest_station)
print()


# -------- Part 5: Conversions (1st-class booster) --------

# Dictionary keys to list
customer_list = list(customer_hours.keys())
print("Customer list from dictionary keys:", customer_list)

# Set to tuple conversion
customer_tuple = tuple(customers_month_two)
print("Customer tuple from set:", customer_tuple)
