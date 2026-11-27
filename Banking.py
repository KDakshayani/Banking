customer_name = input("Enter customer name: ")
balance = float(input("Enter initial account balance: Rs. "))

deposit = float(input("Enter deposit amount: Rs. "))
balance = balance + deposit

withdrawal = float(input("Enter withdrawal amount: Rs. "))
balance = balance - withdrawal

print("\n--- Account Details ---")
print("Customer Name:", customer_name)
print("Updated Balance: Rs.", balance)
