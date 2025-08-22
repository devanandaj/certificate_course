items=[]
while True:
    print("\n1) Add 2) View 3) Exit")
    choice=input("Enter choice: ")
    if choice=="1":
        it=input("Enter item: ").strip()
        if it:
            items.append(it)
            print("Added:",it)
        else:
            print("Empty input ingored.")
    elif choice=="2":
        if not items:
            print("Inventory is empty.")
        else:
            for i,it in enumerate(items,start=1):
                print(i,it)
    elif choice=="3":
        print("Exiting")
        break
    else:
        print("Invalid choice")