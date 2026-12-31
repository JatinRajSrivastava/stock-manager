stock = []

def add_product():
    """Adds a new product to the stock inventory."""
    print("\n--- Add New Product ---")
    name = input("Product Name: ").strip()
    
    try:
        price = float(input("Price ($): "))
        quantity = int(input("Initial Quantity: "))
    except ValueError:
        print("❌ Invalid input! Price must be a number and Quantity must be an integer.")
        return

    if not name or price < 0 or quantity < 0:
        print("Name is required. Price and quantity cannot be negative.")
        return

    category = input("Category (optional): ").strip() or "General"
    
    product_id = len(stock) + 1
    
    product = {
        "id": product_id,
        "name": name,
        "price": price,
        "quantity": quantity,
        "category": category
    }
    
    stock.append(product)
    print(f"✅ Successfully added '{name}' (ID: {product_id})!")


def view_stock():
    """Displays all products currently in stock."""
    print("\n--- Current Inventory ---")
    if not stock:
        print("Inventory is currently empty.")
        return

    print(f"{'ID':<5} | {'Name':<20} | {'Price':<10} | {'Qty':<8} | {'Category':<15}")
    print("-" * 65)
    for p in stock:
        print(f"{p['id']:<5} | {p['name']:<20} | ${p['price']:<9.2f} | {p['quantity']:<8} | {p['category']:<15}")


def update_stock():
    """Restocks or updates quantity for an existing product."""
    print("\n--- Update Product Stock ---")
    try:
        p_id = int(input("Enter Product ID to update: "))
    except ValueError:
        print("❌ Invalid Product ID.")
        return

    # Find the product by ID
    product = next((item for item in stock if item["id"] == p_id), None)
    
    if not product:
        print("❌ Product not found!")
        return

    try:
        added_qty = int(input(f"Enter quantity to add to '{product['name']}' (current: {product['quantity']}): "))
        if product["quantity"] + added_qty < 0:
            print("❌ Cannot reduce stock below 0!")
            return
            
        product["quantity"] += added_qty
        print(f"✅ Updated! New stock for '{product['name']}': {product['quantity']}")
    except ValueError:
        print("❌ Invalid quantity entered.")


def main_menu():
    """Main interactive loop."""
    while True:
        print("\n==============================")
        print("      STOCK MANAGER CLI       ")
        print("==============================")
        print("1. Add New Product")
        print("2. View All Products")
        print("3. Update Product Quantity")
        print("4. Exit")
        
        choice = input("\nSelect an option (1-4): ").strip()

        if choice == "1":
            add_product()
        elif choice == "2":
            view_stock()
        elif choice == "3":
            update_stock()
        elif choice == "4":
            print("\nExiting Stock Manager. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please select 1, 2, 3, or 4.")


if __name__ == "__main__":
    main_menu()