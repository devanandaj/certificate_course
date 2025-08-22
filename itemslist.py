items=["apple","banana","milk","sugar","tea","coffee"]
print(items)
print(items[0])
print(items[1:3])
items.append("bread")
print(items)
if "apple" in items:
    print("apple is present in list")
else:
    print("apple is not present in list")
items.remove("banana")
print(items)
for i,it in enumerate(items,start=1):
    print(i,it)
for i in items:
    print(i)