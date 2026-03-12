import tkinter as tk
from tkinter import simpledialog, messagebox
import math
import sys

class EcommerceApp:
    def __init__(self, root):
        self.root = root
        self.root.title("E-Commerce Analytics System")
        self.root.geometry("650x500")
        
        # Part A – Product Catalog (Data Structures)
        self.product_catalog = {
            "E101": ("Laptop", 65000.0, 8),
            "E102": ("Smartphone", 30000.0, 12),
            "E103": ("Smartwatch", 8000.0, 20),
            "E104": ("Headphones", 2500.0, 25)
        }
        
        # Store orders (Part C)
        self.orders = []
        
        self.setup_ui()

    def setup_ui(self):
        """Sets up the Tkinter User Interface Layout."""
        # Top Header
        header_frame = tk.Frame(self.root, bg="#2c3e50")
        header_frame.pack(side=tk.TOP, fill=tk.X)
        tk.Label(header_frame, text="E-Commerce Analytics System", fg="white", bg="#2c3e50", font=("Helvetica", 16, "bold")).pack(pady=10)

        # Left panel for Navigation buttons
        nav_frame = tk.Frame(self.root, width=200, bg="#ecf0f1", relief=tk.SUNKEN, borderwidth=1)
        nav_frame.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)

        tk.Label(nav_frame, text="Main Menu", bg="#ecf0f1", font=("Helvetica", 13, "bold")).pack(pady=10)

        btn_style = {"font": ("Helvetica", 11), "width": 20, "pady": 5}
        
        tk.Button(nav_frame, text="1. Display Catalog", command=self.display_catalog, **btn_style).pack(pady=5)
        tk.Button(nav_frame, text="2. Place Order", command=self.place_order, **btn_style).pack(pady=5)
        tk.Button(nav_frame, text="3. View Analytics", command=self.view_analytics, **btn_style).pack(pady=5)
        tk.Button(nav_frame, text="4. Save Report", command=self.save_orders, **btn_style).pack(pady=5)
        tk.Button(nav_frame, text="5. Exit", command=self.exit_app, fg="red", **btn_style).pack(pady=20)

        # Right panel for Text Output
        out_frame = tk.Frame(self.root)
        out_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)

        tk.Label(out_frame, text="System Output Display", font=("Helvetica", 12, "bold")).pack(anchor=tk.W)

        # Scrollbar and text area
        scrollbar = tk.Scrollbar(out_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.text_out = tk.Text(out_frame, wrap=tk.WORD, state=tk.DISABLED, font=("Courier", 12), yscrollcommand=scrollbar.set)
        self.text_out.pack(fill=tk.BOTH, expand=True, pady=5)
        scrollbar.config(command=self.text_out.yview)

        self.log_message("Welcome to the E-Commerce Analytics System!\nSelect an option from the menu to begin.")

    def log_message(self, message, clear=False):
        """Helper method to print text securely text box widget."""
        self.text_out.config(state=tk.NORMAL)
        if clear:
            self.text_out.delete(1.0, tk.END)
        self.text_out.insert(tk.END, message + "\n")
        self.text_out.see(tk.END)
        self.text_out.config(state=tk.DISABLED)

    def display_catalog(self):
        msg = "=" * 55 + "\n"
        msg += f"{'Product ID':<12} | {'Product Name':<15} | {'Price':<10} | {'Stock'}\n"
        msg += "-" * 55 + "\n"
        for p_id, details in self.product_catalog.items():
            name, price, stock = details
            msg += f"{p_id:<12} | {name:<15} | ₹{price:<9.2f} | {stock}\n"
        msg += "=" * 55
        self.log_message(msg, clear=True)

    def place_order(self):
        try:
            p_id = simpledialog.askstring("Place Order", "Enter Product ID:")
            if p_id is None: return # Handled cancel
            p_id = p_id.strip()
            
            if p_id not in self.product_catalog:
                raise KeyError(f"Product ID '{p_id}' not found in catalog.")
                
            name, price, stock = self.product_catalog[p_id]
            
            qty = simpledialog.askinteger("Place Order", f"Enter quantity for {name}\n(Available stock: {stock})")
            if qty is None: return
            
            if qty <= 0:
                raise ValueError("Quantity must be positive.")
                
            if qty > stock:
                raise ValueError(f"Quantity exceeds available stock ({stock}).")
                
            order_total = price * qty
            if order_total > 10000:
                order_total -= order_total * 0.10
                
            # Final Bill Amount rounded to 2 decimal places purely mathematical
            final_bill = math.floor(order_total * 100 + 0.5) / 100.0
            
            rating = simpledialog.askinteger("Feedback", "Enter rating (1-5):", minvalue=1, maxvalue=5)
            if rating is None: return
            
            # Stock updated after all validation checks passed
            self.product_catalog[p_id] = (name, price, stock - qty)
            
            self.orders.append({
                "Product ID": p_id,
                "Quantity": qty,
                "Bill Amount": final_bill,
                "Rating": rating
            })
            
            success_msg = (f"Order successful!\n"
                           f"Product: {name}\n"
                           f"Quantity: {qty}\n"
                           f"Final Bill Amount: ₹{final_bill:.2f}\n"
                           f"Rating: {rating}/5")
            
            messagebox.showinfo("Order Placed", success_msg)
            self.log_message(success_msg, clear=True)
            
        except KeyError as ke:
            messagebox.showerror("KeyError", f"Invalid Product: {ke}")
        except ValueError as ve:
            messagebox.showerror("ValueError", f"Invalid Input: {ve}")
        except Exception as e:
            messagebox.showerror("Error", f"An unexpected error occurred: {e}")

    def view_analytics(self):
        if len(self.orders) < 3:
            msg = f"Not enough orders to generate analytics.\n(Current: {len(self.orders)}, Required: 3)"
            messagebox.showinfo("Analytics Summary", msg)
            self.log_message(msg, clear=True)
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
            
        msg = "=" * 40 + "\n"
        msg += "        ANALYTICS SUMMARY\n"
        msg += "=" * 40 + "\n"
        msg += f"Total Revenue Generated : ₹{total_rev:.2f}\n"
        msg += f"Most Frequently Ordered : {most_frequent_name} (ID: {most_frequent_id})\n"
        msg += f"Highest Rated Product   : {highest_rated_name} (ID: {highest_rated_id})\n\n"
        
        msg += "Average Rating per Product:\n"
        for pid, avg in avg_ratings.items():
            name = self.product_catalog[pid][0]
            msg += f" - {name} ({pid}): {avg:.2f} / 5\n"
            
        msg += "\nRemaining Stock Details:\n"
        for pid, details in self.product_catalog.items():
            name, _, stock = details
            msg += f" - {name} ({pid}): {stock} left\n"
        msg += "=" * 40
        
        self.log_message(msg, clear=True)

    def save_orders(self):
        if not self.orders:
            messagebox.showinfo("Notice", "No orders to save.")
            self.log_message("No orders to save.", clear=True)
            return
            
        try:
            with open('orders_report.txt', 'a') as file:
                for order in self.orders:
                    line = f"{order['Product ID']}, {order['Quantity']}, {order['Bill Amount']:.2f}, {order['Rating']}\n"
                    file.write(line)
                    
            success_msg = f"{len(self.orders)} order(s) successfully saved to 'orders_report.txt'."
            self.orders.clear()
            success_msg += "\n> Order session cleared from memory."
            
            messagebox.showinfo("Success", success_msg)
            self.log_message(success_msg, clear=True)
            
        except IOError as e:
            err = f"Could not write to file. Details: {e}"
            messagebox.showerror("IOError", err)
            self.log_message(err, clear=True)
        except Exception as e:
            err = f"An unexpected error occurred: {e}"
            messagebox.showerror("Error", err)
            self.log_message(err, clear=True)

    def exit_app(self):
        if messagebox.askyesno("Exit", "Are you sure you want to exit the E-Commerce System?"):
            self.root.destroy()
            sys.exit(0)

if __name__ == "__main__":
    root = tk.Tk()
    app = EcommerceApp(root)
    root.mainloop()
