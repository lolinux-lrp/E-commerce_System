import sys

def display_catalog(catalog):
    print("\n" + "="*55)
    print(f"{'Product ID':<12} | {'Product Name':<15} | {'Price':<10} | {'Stock'}")
    print("-" * 55)
    for p_id, details in catalog.items():
        name, price, stock = details
        print(f"{p_id:<12} | {name:<15} | ₹{price:<9.2f} | {stock}")
    print("="*55)

def main():
    # Dictionary where Key -> Product ID, Value -> (Product Name, Price, Available Stock)
    product_catalog = {
        "E101": ("Laptop", 65000.0, 8),
        "E102": ("Smartphone", 30000.0, 12),
        "E103": ("Smartwatch", 8000.0, 20),
        "E104": ("Headphones", 2500.0, 25)
    }

    # Menu-Driven Control
    while True:
        print("\n" + "*" * 35)
        print("    E-Commerce Analytics System    ")
        print("*" * 35)
        print("1. Display Product Catalog")
        print("2. Place Order")
        print("3. View Analytics Summary")
        print("4. Save Order Report to File")
        print("5. Exit")
        
        try:
            choice = input("\nEnter your choice (1-5): ").strip()
            
            if choice == '1':
                display_catalog(product_catalog)
                
            elif choice == '2':
                print("\n[Info] 'Place Order' functionality is not implemented (Only Part A & B required).")
                
            elif choice == '3':
                print("\n[Info] 'Analytics Summary' functionality is not implemented (Only Part A & B required).")
                
            elif choice == '4':
                print("\n[Info] 'Save Order Report' functionality is not implemented (Only Part A & B required).")
                
            elif choice == '5':
                print("\nExiting the E-Commerce System. Have a great day!")
                sys.exit(0)
                
            else:
                print("\n[Error] Invalid choice! Please enter a number between 1 and 5.")
                
        except EOFError:
            # Handle Ctrl+D 
            print("\nExiting the E-Commerce System. Have a great day!")
            sys.exit(0)
        except KeyboardInterrupt:
            # Handle Ctrl+C 
            print("\n\nOperation cancelled by user. Exiting...")
            sys.exit(0)
        except Exception as e:
            print(f"\n[Error] An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
