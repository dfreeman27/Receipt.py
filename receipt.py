# STORE RECEIPT
# Convert string prices and quantities into numeric values
# so they can be used in calculations.

# Item information
item1_name = "Notebook"
item1_price = "4.99"
item1_qty = "2"

item2_name = "Pen Pack"
item2_price = "7.50"
item2_qty = "1"

item3_name = "Backpack"
item3_price = "34.99"
item3_qty = "1"

tax_rate = "0.075"


# Convert prices to floats and quantities to integers.
price1 = float(item1_price)
qty1 = int(item1_qty)

price2 = float(item2_price)
qty2 = int(item2_qty)

price3 = float(item3_price)
qty3 = int(item3_qty)

tax_rate = float(tax_rate)


# Calculate the total cost of each item.
line1 = price1 * qty1
line2 = price2 * qty2
line3 = price3 * qty3


# Calculate subtotal, tax, and final total.
subtotal = line1 + line2 + line3
tax = round(subtotal * tax_rate, 2)
total = subtotal + tax


# Display the formatted receipt.
print("=" * 45)
print(f"{'STORE RECEIPT':^45}")
print("=" * 45)

print(f"{'Item':<16}{'Price':>8} {'Qty':>5} {'Total':>12}")
print("-" * 45)

print(f"{item1_name:<16}${price1:>7.2f} {qty1:>5} ${line1:>11.2f}")
print(f"{item2_name:<16}${price2:>7.2f} {qty2:>5} ${line2:>11.2f}")
print(f"{item3_name:<16}${price3:>7.2f} {qty3:>5} ${line3:>11.2f}")

print("-" * 45)

print(f"{'Subtotal:':<32}${subtotal:>11.2f}")
print(f"{f'Tax ({tax_rate:.1%}):':<32}${tax:>11.2f}")

print("=" * 45)
print(f"{'TOTAL:':<32}${total:>11.2f}")
print("=" * 45)