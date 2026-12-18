
import json
import os
from datetime import datetime

PRODUCTS_FILE = "products.json"
SALES_FILE = "sales.json"

# ---------------- PRODUCT DATABASE ----------------

def load_data(filename):
    if not os.path.exists(filename):
        return []
    with open(filename, "r", encoding="utf-8") as file:
        return json.load(file)


def save_data(filename, data):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


def initialize_products():
    if not os.path.exists(PRODUCTS_FILE):
        products = [
            {"id": 1, "name": "Laptop", "price": 750, "stock": 5},
            {"id": 2, "name": "Mouse", "price": 25, "stock": 20},
            {"id": 3, "name": "Keyboard", "price": 45, "stock": 15},
            {"id": 4, "name": "Monitor", "price": 220, "stock": 8},
            {"id": 5, "name": "Headphone", "price": 80, "stock": 12}
        ]
        save_data(PRODUCTS_FILE, products)


# ---------------- SHOPPING CART ----------------

class ShoppingCart:

    def __init__(self):
        self.cart = []

    def display_products(self):
        products = load_data(PRODUCTS_FILE)

        print("\n========== PRODUCT LIST ==========")

        for product in products:
            print(
                f"ID: {product['id']} | "
                f"{product['name']} | "
                f"Price: ${product['price']} | "
                f"Stock: {product['stock']}"
            )

    def add_product(self, product_id, quantity):
        products = load_data(PRODUCTS_FILE)

        for product in products:
            if product["id"] == product_id:

                if quantity <= 0:
                    print("Invalid quantity!")
                    return

                existing = next(
                    (item for item in self.cart
                     if item["id"] == product_id),
                    None
                )

                current_quantity = (
                    existing["quantity"] if existing else 0
                )

                if current_quantity + quantity > product["stock"]:
                    print("Not enough stock!")
                    return

                if existing:
                    existing["quantity"] += quantity
                else:
                    self.cart.append({
                        "id": product["id"],
                        "name": product["name"],
                        "price": product["price"],
                        "quantity": quantity
                    })

                print(f"{product['name']} added to cart!")
                return

        print("Product not found!")

    def remove_product(self, product_id):
        for item in self.cart:
            if item["id"] == product_id:
                self.cart.remove(item)
                print("Product removed!")
                return

        print("Product not found in cart!")

    def display_cart(self):
        if not self.cart:
            print("\nYour cart is empty!")
            return

        print("\n========== YOUR CART ==========")

        for item in self.cart:
            total = item["price"] * item["quantity"]

            print(
                f"{item['name']} | "
                f"Quantity: {item['quantity']} | "
                f"Total: ${total}"
            )

        print("--------------------------------")

        subtotal = self.calculate_subtotal()
        print(f"Subtotal: ${subtotal:.2f}")

    def calculate_subtotal(self):
        return sum(
            item["price"] * item["quantity"]
            for item in self.cart
        )

    def checkout(self):

        if not self.cart:
            print("Cart is empty!")
            return

        products = load_data(PRODUCTS_FILE)

        subtotal = self.calculate_subtotal()

        discount = 0.10 if subtotal >= 500 else 0

        discount_amount = subtotal * discount

        tax = (subtotal - discount_amount) * 0.09

        final_total = subtotal - discount_amount + tax

        print("\n========== CHECKOUT ==========")
        print(f"Subtotal: ${subtotal:.2f}")
        print(f"Discount: ${discount_amount:.2f}")
        print(f"Tax: ${tax:.2f}")
        print(f"FINAL TOTAL: ${final_total:.2f}")

        confirm = input("\nConfirm purchase? (y/n): ").lower()

        if confirm != "y":
            print("Purchase cancelled.")
            return

        for item in self.cart:
            for product in products:
                if product["id"] == item["id"]:
                    product["stock"] -= item["quantity"]

        save_data(PRODUCTS_FILE, products)

        sales = load_data(SALES_FILE)

        invoice = {
            "invoice_id": len(sales) + 1,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "items": self.cart.copy(),
            "subtotal": subtotal,
            "discount": discount_amount,
            "tax": tax,
            "final_total": round(final_total, 2)
        }

        sales.append(invoice)
        save_data(SALES_FILE, sales)

        print("\nPurchase successful!")
        print(f"Invoice Number: {invoice['invoice_id']}")

        self.cart.clear()


# ---------------- SALES REPORT ----------------

def sales_report():

    sales = load_data(SALES_FILE)

    if not sales:
        print("\nNo sales recorded yet.")
        return

    total_revenue = sum(
        sale["final_total"] for sale in sales
    )

    print("\n========== SALES REPORT ==========")
    print(f"Total Orders: {len(sales)}")
    print(f"Total Revenue: ${total_revenue:.2f}")

    for sale in sales:
        print(
            f"Invoice #{sale['invoice_id']} | "
            f"{sale['date']} | "
            f"${sale['final_total']:.2f}"
        )


# ---------------- MAIN APPLICATION ----------------

def main():

    initialize_products()

    cart = ShoppingCart()

    while True:

        print("\n" + "=" * 40)
        print("       SHOPPING CART SYSTEM")
        print("=" * 40)

        print("1. Show Products")
        print("2. Add Product")
        print("3. Remove Product")
        print("4. View Shopping Cart")
        print("5. Checkout")
        print("6. Sales Report")
        print("7. Exit")

        choice = input("\nSelect an option: ")

        if choice == "1":
            cart.display_products()

        elif choice == "2":
            try:
                product_id = int(input("Enter Product ID: "))
                quantity = int(input("Enter Quantity: "))
                cart.add_product(product_id, quantity)
            except ValueError:
                print("Please enter valid numbers!")

        elif choice == "3":
            try:
                product_id = int(input("Enter Product ID: "))
                cart.remove_product(product_id)
            except ValueError:
                print("Invalid Product ID!")

        elif choice == "4":
            cart.display_cart()

        elif choice == "5":
            cart.checkout()

        elif choice == "6":
            sales_report()

        elif choice == "7":
            print("Thank you for shopping!")
            break

        else:
            print("Invalid option!")


if __name__ == "__main__":
    main()
