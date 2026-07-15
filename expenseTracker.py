expenses = []

categories = ["Food", "Transport", "Shopping", "Other"]

while True:
    print("""1. Add expense
2. View all expenses
3. View total spent
4. Filter by category
5. Exit""")
    
    choose = int(input("Choose: "))
    
    if choose == 1:
        print("Select a category:")
        for i, cat in enumerate(categories, start=1): # here i would be number ennummerate is counter func
            print(f"{i}. {cat}")
        
        cc = int(input("Choose category: "))
        if cc in [1, 2, 3]:
            category_chosen = categories[cc - 1]
        elif cc == 4:
            category_chosen = input("Enter custom category: ")
        else:
            print("Invalid category choice.")
            continue  # back to main menu
        
        amount = int(input("Enter the amount: "))
        expenses.append({"category": category_chosen, "amount": amount})
        print("Expense added:", expenses[-1])
    
    elif choose == 2:
        print("All expenses:")
        for exp in expenses:
            print(f"{exp['category']} - {exp['amount']}")
    
    elif choose == 3:
        total = sum(exp["amount"] for exp in expenses)
        print("Total spent:", total)
    
    elif choose == 4:
        filter_cat = input("Enter category to filter: ")
        filtered = [exp for exp in expenses if exp["category"] == filter_cat]
        print(f"Expenses in {filter_cat}:")
        for exp in filtered:
            print(f"{exp['category']} - {exp['amount']}")
    
    elif choose == 5:
        print("Exiting...")
        break
