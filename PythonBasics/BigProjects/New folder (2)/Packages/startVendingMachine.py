def startVendingMachine(products):
    print("Welcome to the vending machine!")
    print("Available products:")
    for product in products:
        print(f"{product['item']} - {product['type']} - {product['id']} - {product['price']}")