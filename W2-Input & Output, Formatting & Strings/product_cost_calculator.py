product_name = input("Enter product name: ")
price = input("Enter price: ")
quantity= int(input("Enter quantity: "))
total_cost = price * quantity
print("You bought", quantity, "of", product_name)
print("Total cost is", total_cost)