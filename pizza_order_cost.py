# pizza_order_cost.py
# This program calculates the total cost of a pizza order

# Get user input
pizza_size = input("Enter pizza size (small or large): ").lower()
num_toppings = int(input("Enter number of toppings: "))
delivery_distance = int(input("Enter delivery distance in miles: "))

# Determine base cost based on pizza size
if pizza_size == "small":
    base_cost = 8
elif pizza_size == "large":
    base_cost = 12
else:
    print("Invalid pizza size entered.")
    exit()

# Calculate topping cost
topping_cost = num_toppings * 1

# Calculate delivery fee
if delivery_distance <= 5:
    delivery_fee = 2
else:
    delivery_fee = 2 + (delivery_distance - 5)

# Calculate total cost
total_cost = base_cost + topping_cost + delivery_fee

# Display the total cost
print(f"Your total pizza order cost is: ${total_cost}")