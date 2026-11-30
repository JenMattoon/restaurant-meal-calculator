try:
    food_charge = float(input("Enter the cost of your food: $"))
except ValueError:
    print("Please enter a valid number.")
    exit()
if food_charge < 0:
    print("Food charge cannot be negative.")
    exit()

tip = food_charge * 0.18
tax = food_charge * 0.07

total = food_charge + tip + tax

print("\n--- Restaurant Bill ---")
print(f"Food Charge: ${food_charge:.2f}")
print(f"Tip (18%): ${tip:.2f}")
print(f"Sales Tax (7%): ${tax:.2f}")
print(f"Final Total: ${total:.2f}")