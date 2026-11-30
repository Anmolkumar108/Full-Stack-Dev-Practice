print("=" * 40)
print("     SMART SHOPPING & BILLING SYSTEM")
print("=" * 40)


customer_name = input("Enter Customer Name: ")
mobile_number = input("Enter Mobile Number: ")

# ======= Product 1 Details =======
print("\n Enter Product 1 Details:")
p1_name = input("Enter Product 1 Name: ")
p1_price = float(input("Enter Product 1 Price: "))
p1_quantity = int(input("Enter Product 1 Quantity: "))

# ====== Product 2 Details =======
print("\n Enter Product 2 Details:")
p2_name = input("Enter Product 2 Name: ")
p2_price = float(input("Enter Product 2 Price: "))
p2_quantity = int(input("Enter Product 2 Quantity: "))

# ====== Product 3 Details =======
print("\n Enter Product 3 Details:")
p3_name = input("Enter Product 3 Name: ")
p3_price = float(input("Enter Product 3 Price: "))
p3_quantity = int(input("Enter Product 3 Quantity: "))

p1_total = p1_price * p1_quantity
p2_total = p2_price * p2_quantity
p3_total = p3_price * p3_quantity

subtotal = 0.0
subtotal += p1_total
subtotal += p2_total
subtotal += p3_total

discount = subtotal * 0.10 if subtotal >= 5000 else 0.0
gst = (subtotal - discount) * 0.05
final_amount = subtotal - discount + gst
payment_mode = input("Enter Payment Mode (Cash/Card/UPI): ").strip()

gift_status = None
if subtotal > 2000 and subtotal < 10000:
    gift_status = "Free Carry Bag & Coupon"

print("\n\n")
print("=" * 40)
print("     SMART SHOPPING MART")
print("=" * 40)
print("")
print("Customer Name: ", customer_name)
print("Mobile Number: ", mobile_number)
print("")
print("=" * 40)
print("-" * 40)
print(f"{'Product':<13} {'Price':>6} {'Qty':>5} {'Total':>10}")
print("-" * 40)
print(f"{p1_name:<13} {int(p1_price):>6} {p1_quantity:>5} {int(p1_total):>10}")
print(f"{p2_name:<13} {int(p2_price):>6} {p2_quantity:>5} {int(p2_total):>10}")
print(f"{p3_name:<13} {int(p3_price):>6} {p3_quantity:>5} {int(p3_total):>10}")
print("-" * 40)
print()
print(f"{'Subtotal:':<24} ₹{int(subtotal):,}")
print(f"{'Discount:':<24} ₹{int(discount):,}")
print(f"{'GST (5%):':<24} ₹{int(gst):,}")
print()
print("-" * 40)
print(f"{'Final Amount:':<24} ₹{int(final_amount):,}")
print(f"{'Payment Mode:':<24} {payment_mode}")

# Using Identity Operator ('is not')
if gift_status is not None:
    print(f"{'Bonus Offer:':<24} {gift_status}")

print("-" * 40)
print()
print("       THANK YOU FOR SHOPPING!")
print("=" * 40)