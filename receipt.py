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

print ("="*40)
print ("STORE RECEIPT")
print ("="*40)

# item_name, item_price, item_qty

print(f"{item1_name}   ${item1_price} x 2  ${float(item1_price) * int(item1_qty):.2f}")
print(f"{item2_name}   ${item2_price} x 1  ${float(item2_price) * int(item2_qty):.2f}")
print(f"{item3_name}   ${item3_price} x 1  ${float(item3_price) * int(item3_qty):.2f}")

print ("-"*40)

#subtotal, tax, total

print(f"Subtotal: ${float(item1_price) * int(item1_qty) + float(item2_price) * int(item2_qty) + float(item3_price) * int(item3_qty):.2f}")

print(f"Tax: ({float(tax_rate) * 100}%) ${((float(item1_price) * int(item1_qty) + float(item2_price) * int(item2_qty) + float(item3_price) * int(item3_qty)) * float(tax_rate)):.2f}")

print("="*40)
print(f"Total: ${((float(item1_price) * int(item1_qty) + float(item2_price) * int(item2_qty) + float(item3_price) * int(item3_qty)) * (1 + float(tax_rate))):.2f}")
print("="*40)

# The code above calculates the subtotal, tax, and total for three items in a store receipt format. It uses string formatting to display the prices and quantities neatly. The tax rate is applied to the subtotal to calculate the total amount due.