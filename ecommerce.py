import math
import sys

class EcommerceApp:
    def __init__(self):
        # Product Catalog with initial inventory
        self.product_catalog = {
            "E101": ("Laptop", 65000.0, 8),
            "E102": ("Smartphone", 30000.0, 12),
            "E103": ("Smartwatch", 8000.0, 20),
            "E104": ("Headphones", 2500.0, 25)
        }
        
        # In-memory storage for current session's orders
        self.orders = []

    def display_catalog(self):
        print("=" * 55)
        print(f"{'Product ID':<12} | {'Product Name':<15} | {'Price':<10} | {'Stock'}")
        print("-" * 55)
        for p_id, details in self.product_catalog.items():
            name, price, stock = details
            print(f"{p_id:<12} | {name:<15} | ₹{price:<9.2f} | {stock}")
        print("=" * 55)

    def place_order(self):
        try:
            p_id = input("Enter Product ID: ").strip()
            if not p_id:
                print("Order cancelled.")
                return

            if p_id not in self.product_catalog:
                print(f"Oops! Product ID '{p_id}' wasn't found in our catalog.\n")
                return
                
            name, price, stock = self.product_catalog[p_id]
            
            qty_input = input(f"How many {name}(s) would you like? (Available: {stock}): ").strip()
            if not qty_input:
                print("Order cancelled.")
                return
            qty = int(qty_input)
            
            if qty <= 0:
                print("Please enter a positive quantity.\n")
                return
                
            if qty > stock:
                print(f"Sorry, we only have {stock} in stock.\n")
                return
                
            order_total = price * qty
            
            # Apply a 10% discount for orders above ₹10,000
            if order_total > 10000:
                order_total -= order_total * 0.10
                
            # Round the final bill to 2 decimal places
            final_bill = math.floor(order_total * 100 + 0.5) / 100.0
            
            rating_input = input("Please rate your experience (1-5): ").strip()
            if not rating_input:
                print("Order cancelled.")
                return
            rating = int(rating_input)
            
            if rating < 1 or rating > 5:
                print("Please provide a rating between 1 and 5.\n")
                return
            
            # Update stock in the catalog
            self.product_catalog[p_id] = (name, price, stock - qty)
            
            # Record the order
            self.orders.append({
                "Product ID": p_id,
                "Quantity": qty,
                "Bill Amount": final_bill,
                "Rating": rating
            })
            
            print("\nAwesome! Your order was successful.")
            print(f"Product: {name}")
            print(f"Quantity: {qty}")
            print(f"Final Bill Amount: ₹{final_bill:.2f}")
            print(f"Rating: {rating}/5\n")
            
        except ValueError:
            print("That doesn't look like a valid number. Please try again.\n")
        except Exception as e:
            print(f"Something went wrong: {e}\n")

    def view_analytics(self):
        if len(self.orders) < 3:
            print(f"We need at least 3 orders to generate analytics. (Current orders: {len(self.orders)})\n")
            return
            
        total_rev = sum(order["Bill Amount"] for order in self.orders)
        
        product_freq = {}
        product_ratings = {}
        
        for order in self.orders:
            pid = order["Product ID"]
            qty = order["Quantity"]
            rating = order["Rating"]
            
            product_freq[pid] = product_freq.get(pid, 0) + qty
            if pid not in product_ratings:
                product_ratings[pid] = []
            product_ratings[pid].append(rating)
            
        most_frequent_id = max(product_freq, key=product_freq.get)
        most_frequent_name = self.product_catalog[most_frequent_id][0]
            
        avg_ratings = {}
        for pid, ratings in product_ratings.items():
            avg_ratings[pid] = sum(ratings) / len(ratings)
            
        highest_rated_id = max(avg_ratings, key=avg_ratings.get)
        highest_rated_name = self.product_catalog[highest_rated_id][0]
            
        print("=" * 40)
        print("        ANALYTICS SUMMARY")
        print("=" * 40)
        print(f"Total Revenue Generated : ₹{total_rev:.2f}")
        print(f"Most Frequently Ordered : {most_frequent_name} (ID: {most_frequent_id})")
        print(f"Highest Rated Product   : {highest_rated_name} (ID: {highest_rated_id})\n")
        
        print("Average Rating:")
        for pid, avg in avg_ratings.items():
            name = self.product_catalog[pid][0]
            print(f" - {name} ({pid}): {avg:.2f} / 5")
            
        print("\nRemaining Stock:")
        for pid, details in self.product_catalog.items():
            name, _, stock = details
            print(f" - {name} ({pid}): {stock} left")
        print("=" * 40 + "\n")

    def save_orders(self):
        if not self.orders:
            print("No orders to save at the moment.\n")
            return
            
        try:
            with open('orders_report.txt', 'a') as file:
                for order in self.orders:
                    line = f"{order['Product ID']}, {order['Quantity']}, {order['Bill Amount']:.2f}, {order['Rating']}\n"
                    file.write(line)
                    
            print(f"Success! {len(self.orders)} order(s) saved to 'orders_report.txt'.")
            
            # Clear orders after saving to avoid duplicates
            self.orders.clear()
            print("Session cleared from memory.\n")
            
        except Exception as e:
            print(f"Uh oh, couldn't save the orders: {e}\n")

    def run(self):
        print("Welcome to the E-Commerce Analytics System!\n")
        while True:
            print("--- Main Menu ---")
            print("1. Display Catalog")
            print("2. Place Order")
            print("3. View Analytics")
            print("4. Save Report")
            print("5. Exit")
            
            choice = input("\nSelect an option (1-5): ").strip()
            print()
            
            if choice == "1":
                self.display_catalog()
            elif choice == "2":
                self.place_order()
            elif choice == "3":
                self.view_analytics()
            elif choice == "4":
                self.save_orders()
            elif choice == "5":
                print("Thanks for using the E-Commerce Analytics System. See ya!")
                sys.exit(0)
            else:
                print("Invalid choice. Please select an option between 1 and 5.\n")

if __name__ == "__main__":
    app = EcommerceApp()
    app.run()
