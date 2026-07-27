expenses = []  # list of all expenses in form of dictionary
print("Welcome to expense tracker:  ")

while True:
    print("\n===MENU===")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Kharcha")
    print("4. Exit")

    choice = int(input("Please enter your choice : "))

    # 1. ADD EXPENSES 
    if (choice == 1):
        date = input("Kis date par kharcha kiya thaa..? : ")
        category = input("Kis type ka kharcha tha...? : ")
        description = input("Aur details batao..? : ")
        amount = float(input("Kitne ka kharcha kiya...? : "))

        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expenses.append(expense)
        print("\nDone Bro. Expense is added")

    # 2. VIEW ALL EXPENSES (Fixed indentation and changed to elif)
    elif (choice == 2):
        if len(expenses) == 0:
            print("\nJaao pehle kharcha karo")
        else:
            print("\n===YOUR ALL EXPENSES===")
            count = 1
            for eachKharcha in expenses:
                print(f"Kharcha number {count} -> Date: {eachKharcha['date']}, Category: {eachKharcha['category']}, Details: {eachKharcha['description']}, Amount: ₹{eachKharcha['amount']}")
                count += 1

    # 3. VIEW TOTAL SPENDING
    elif (choice == 3):
        total = 0 
        for eachKharcha in expenses:
            total = total + eachKharcha["amount"]   

        print("\nTOTAL KHARCHA = ₹", total)    

    # 4. EXIT
    elif (choice == 4):
        print("\nDhanyawaad aapne hamara system use kiya")
        break

    # INVALID HANDLING
    else:
        print("\nINVALID CHOICE. TRY AGAIN")

