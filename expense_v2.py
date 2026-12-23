print("--- SMART EXPENSE CALCULATOR ---")

item = input("Item name: ")

try:
    unit_price = float(input("Unit price ($): "))
    quantity = int(input("Quantity: "))
    tax_rate = float(input("Tax percentage (e.g., 8.5 for 8.5%): "))

    subtotal = unit_price * quantity
    tax_amount = subtotal * (tax_rate / 100)
    final_total = subtotal + tax_amount

    print("\n=========================")
    print(f"ITEM:     {item}")
    print(f"QTY:      {quantity} @ ${unit_price:.2f}")
    print(f"SUBTOTAL: ${subtotal:.2f}")
    print(f"TAX:      ${tax_amount:.2f}")
    print(f"TOTAL:    ${final_total:.2f}")
    print("=========================")

except ValueError:
    print("\n[ERROR] Invalid input. Please enter numeric values for price, quantity, and tax.")
