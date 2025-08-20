import json
import os

# Inventory file
INVENTORY_FILE = 'inventory.json'

# Load or initialize inventory
def load_inventory():
    if os.path.exists(INVENTORY_FILE):
        with open(INVENTORY_FILE, 'r') as file:
            return json.load(file)
    else:
        return {}

# Save inventory to file
def save_inventory(inventory):
    with open(INVENTORY_FILE, 'w') as file:
        json.dump(inventory, file, indent=4)

# Display inventory
def view_inventory(inventory):
    print("\n--- Inventory ---")
    if not inventory:
        print("No items in inventory.")
        return
    for product, details in inventory.items():
        print(f"{product.title()} | Price: ₹{details['price']} | Stock: {details['quantity']}")

# Add product to inventory
def add_product(inventory):
    product = input("Enter product name: ").lower()
    price = float(input("Enter price: "))
    quantity = int(input("Enter quantity: "))
    
    if product in inventory:
        inventory[product]['quantity'] += quantity
        inventory[product]['price'] = price  # Optional: update price
    else:
        inventory[product] = {'price': price, 'quantity': quantity}
    print(f"{product.title()} added/updated.")
    save_inventory(inventory)

# Purchase product
def buy_product(inventory):
    cart = {}
    total = 0
    while True:
        view_inventory(inventory)
        product = input("\nEnter product to buy (or 'done' to finish): ").lower()
        if product == 'done':
            break
        if product not in inventory:
            print("Product not found.")
            continue
        quantity = int(input("Enter quantity: "))
        if quantity > inventory[product]['quantity']:
            print("Not enough stock.")
            continue
        price = inventory[product]['price'] * quantity
        total += price
        cart[product] = {'quantity': quantity, 'price': price}
        inventory[product]['quantity'] -= quantity
        print(f"Added {quantity} x {product.title()} to cart.")
    print("\n--- Bill ---")
    for item, details in cart.items():
        print(f"{item.title()} x {details['quantity']} = ₹{details['price']}")
    print(f"Total: ₹{total}")
    save_inventory(inventory)

# Main menu
def main():
    inventory = load_inventory()
    while True:
        print("\n--- Grocery Store Management ---")
        print("1. View Inventory")
        print("2. Add Product")
        print("3. Buy Products")
        print("4. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            view_inventory(inventory)
        elif choice == '2':
            add_product(inventory)
        elif choice == '3':
            buy_product(inventory)
        elif choice == '4':
            print("Exiting... Thank you!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()

