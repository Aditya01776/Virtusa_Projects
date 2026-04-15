expenses=[]
def add_expense():
    date=input("Enter Date: ")
    category=input("Enter Category: ")
    amount= float(input("Enter Amount: "))
    description=input("Enter description: ")

    expenses.append({
        "date":date,
        "category":category,
        "amount":amount,
        "description":description
    })

    print("Expenses added!!!")

def vie_expenses():
    if not expenses:
        print("no expenses!!!")
        return
    for e in expenses:
        print(e)
def show_summary():
    total=0
    category_total={}

    for e in expenses:
        total+=["amount"]

        cat=e["category"]
        if cat in category_total:
            category_total[cat]+=e["amount"]
        else:
            category_total[cat]=e["amount"]


    print("\n Total Expenses:",total)
    print("Category wise:")
    for k,v in category_total.items():
        print(k,":",v)

while True:
    print("\n1.Add Expense")
    print("2.View Expense")
    print("3.Show Summary")
    print("4.Exit")


    choice=input("Enter choice: ")
    if choice=='1':
        add_expense()
    elif choice=='2':
        view_expenses()
    elif choice=='3':
        show_summary()
    elif choice=='4':
        print("Exiting...")
        break
    else:
        print("Invalid Choice!")
        