sandwich_orders = ["samwich", "bublebitch", "pedoberich"]
finished_sandwiches = []
while sandwich_orders:
    a = sandwich_orders.pop(0)
    
    print(f"«I made your tuna sandwich {a}")
    finished_sandwiches.append(a)


print("ебашу эти сендвичи")
for i in finished_sandwiches:
    print(i)