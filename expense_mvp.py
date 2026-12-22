print("--- QUICK EXPENSE LOGGER ---")

item = input("What did you buy? ")
price_text = input("How much did it cost? ")
price = float(price_text)

print("\n--- RECEIPT ---")
print(f"Item: {item}")
print(f"Total: ${price:.2f}")