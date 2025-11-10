# main_project.py
import bank_module as bank

while True:
    print("""
------------------------------------------------------------
                  Banking Information System
------------------------------------------------------------
1. Add New Customer (Open Account)
2. Delete Customer (Close Account)
3. Withdraw (Update Balance)
4. Deposit (Update Balance)
5. View Customer Details
6. View All Customer Details
7. Search Customer Details
8. PIN Update
9. Exit
------------------------------------------------------------
    """)
    try:
        choice = int(input("Enter Your Choice: "))
    except ValueError:
        print("❌ Please enter a valid number!")
        continue

    match choice:
        case 1:
            bank.add_customer()
        case 2:
            bank.delete_customer()
        case 3:
            bank.withdraw()
        case 4:
            bank.deposit()
        case 5:
            bank.view_customer()
        case 6:
            bank.view_all_customers()
        case 7:
            bank.search_customer()
        case 8:
            bank.pin_update()
        case 9:
            print("✅ Thank you for using the Banking System!")
            break
        case _:
            print("❌ Invalid Choice! Please try again.")
