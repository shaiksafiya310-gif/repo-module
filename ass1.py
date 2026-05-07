products = [
    "iPhone14:Electronics:89999:15",
    "Samsung_TV:Electronics:45000:0",
    "Nike_Shoes:Fashion:8999:25",
    "Adidas_Shirt:Fashion:2999:10",
    "MacBook:Electronics:129999:5",
    "Levi_Jeans:Fashion:4999:0",
    "iPad:Electronics:35999:12"
]
inventory = {}
 
for item in products:
    name, category, price, stock = item.split(":")
   
    inventory[name] = {
        "category": category,
        "price": int(price),
        "stock": int(stock)
    }
 
most_expensive = {}
 
for name, details in inventory.items():
    category = details["category"]
   
    if category not in most_expensive:
        most_expensive[category] = (name, details["price"])
    else:
        if details["price"] > most_expensive[category][1]:
            most_expensive[category] = (name, details["price"])
 
out_of_stock = []
 
for name, details in inventory.items():
    if details["stock"] == 0:
        out_of_stock.append((name, details["category"]))
 
category_value = {}
 
for name, details in inventory.items():
    category = details["category"]
    total_value = details["price"] * details["stock"]
   
    category_value[category] = category_value.get(category, 0) + total_value
 
print("Product Inventory Analysis:\n")
 
print("Category-wise Most Expensive Products:")
for category, data in most_expensive.items():
    print(f"{category}: {data[0]} (₹{data[1]})")
 
print("\nOut of Stock Products:")
for product, category in out_of_stock:
    print(f"- {product} ({category})")
 
print("\nCategory-wise Total Inventory Value:")
for category, value in category_value.items():
    print(f"{category}: ₹{value}")
 