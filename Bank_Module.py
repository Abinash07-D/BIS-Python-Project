
# bank_module.py
import pickle

FILENAME = "BankCustomer.data"

# ----------------------------------------------------------
# Load and Save Functions
# ----------------------------------------------------------
def load_data():
    try:
        with open(FILENAME, "rb") as f:
            return pickle.load(f)
    except FileNotFoundError:
        return []

def save_data(customers):
    with open(FILENAME, "wb") as f:
        pickle.dump(customers, f)

# ----------------------------------------------------------
# Banking Operations
# ----------------------------------------------------------
def add_customer():
    customers = load_data()
    acno = int(input("Enter Account Number: "))
    name = input("Enter Customer Name: ")
    bal = float(input("Enter Opening Balance: "))
    pin = int(input("Set PIN: "))
    customers.append({"acno": acno, "name": name, "bal": bal, "pin": pin})
    save_data(customers)
    print("✅ Account created successfully!")


def delete_customer():
    customers = load_data()
    acno = int(input("Enter Account Number to delete: "))
    for c in customers:
        if c["acno"] == acno:
            customers.remove(c)
            save_data(customers)
            print("✅ Account deleted successfully!")
            return
    print("❌ Account not found!")


def withdraw():
    customers = load_data()
    acno = int(input("Enter Account Number: "))
    amt = float(input("Enter amount to withdraw: "))
    for c in customers:
        if c["acno"] == acno:
            if c["bal"] >= amt:
                c["bal"] -= amt
                save_data(customers)
                print("✅ Withdrawal successful!")
            else:
                print("❌ Insufficient balance!")
            return
    print("❌ Account not found!")


def deposit():
    customers = load_data()
    acno = int(input("Enter Account Number: "))
    amt = float(input("Enter amount to deposit: "))
    for c in customers:
        if c["acno"] == acno:
            c["bal"] += amt
            save_data(customers)
            print("✅ Deposit successful!")
            return
    print("❌ Account not found!")


def view_customer():
    customers = load_data()
    acno = int(input("Enter Account Number: "))
    print("\nAcno      Name           Balance   PIN")
    print("--------------------------------------")
    for c in customers:
        if c["acno"] == acno:
            print(f"{c['acno']:<10}{c['name']:<15}{c['bal']:<10}{c['pin']:<10}")
            return
    print("❌ Account not found!")


def view_all_customers():
    customers = load_data()
    if not customers:
        print("⚠️ No customers found.")
        return
    print("\nAcno      Name           Balance   PIN")
    print("--------------------------------------")
    for c in customers:
        print(f"{c['acno']:<10}{c['name']:<15}{c['bal']:<10}{c['pin']:<10}")


def search_customer():
    customers = load_data()
    name = input("Enter Customer Name: ").lower()
    found = False
    print("\nAcno      Name           Balance   PIN")
    print("--------------------------------------")
    for c in customers:
        if c["name"].lower() == name:
            print(f"{c['acno']:<10}{c['name']:<15}{c['bal']:<10}{c['pin']:<10}")
            found = True
    if not found:
        print("❌ Customer not found!")


def pin_update():
    customers = load_data()
    acno = int(input("Enter Account Number: "))
    old_pin = int(input("Enter Old PIN: "))
    for c in customers:
        if c["acno"] == acno and c["pin"] == old_pin:
            new_pin = int(input("Enter New PIN: "))
            c["pin"] = new_pin
            save_data(customers)
            print("✅ PIN updated successfully!")
            return
    print("❌ Incorrect Account or PIN!")
