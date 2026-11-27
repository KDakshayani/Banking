customer_name = input("Enter customer name: ")
balance = float(input("Enter initial account balance: Rs. "))

deposit = float(input("Enter deposit amount: Rs. "))
balance = balance + deposit

withdrawal = float(input("Enter withdrawal amount: Rs. "))

if balance - withdrawal >= 2000:
    balance = balance - withdrawal
    print("Withdrawal successful!")
else:
    print("Withdrawal denied!")
    print("Minimum balance of Rs. 2000 must be maintained.")

print("\n--- Account Details ---")
print("Customer Name:", customer_name)
print("Updated Balance: Rs.", balance)
