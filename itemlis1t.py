#items=[{"name":"apple","quantity":3,"price":25},
#       {"name":"banana","quantity":4,"price":15},
#       {"name":"sugar","quantity":1,"price":10},
#       {"name":"tea","quantity":5,"price":55},
#       {"name":"coffee","quantity":2,"price":60}]
#print(items)
items = []
n = int(input("How many items do you want to enter? "))
for i in range(n):
    print(f"Enter details for item {i+1}:")
    name = input("Name: ")
    quantity = int(input("Quantity: "))
    price = float(input("Price: "))
    if price>1000:
        discount=(10/100)*price
        price=price-discount
    item = {
        "name": name,
        "quantity": quantity,
        "price": price
    }
    items.append(item)
print("Your items list:")
print(items)                             