sandwich_orders = ["samwich", 'pastrami', "bublebitch", 'pastrami', "pedoberich"]
print(sandwich_orders)

while "pastrami" in sandwich_orders:
    sandwich_orders.remove("pastrami")
print(sandwich_orders)