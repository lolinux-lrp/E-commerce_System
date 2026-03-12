# E-Commerce Analytics System

A simple, interactive E-Commerce Order and Review Analytics System built with Python. Initially designed as a command-line interface (CLI) application, it has been fully upgraded to feature a clean, user-friendly Graphical User Interface (GUI) using the built-in `tkinter` library.

## Features

This project demonstrates structured programming using Python fundamentals, data structures, and standard libraries:

- **Product Catalog (Dictionary):** Maintains products with their IDs, names, prices, and available stock.
- **Interactive UI (Tkinter):** A 5-option menu system with clickable buttons, input dialogs, and a text display panel.
- **Order Processing:** Calculates bills with conditional discounts (10% off for orders over ₹10,000) and handles stock deduction.
- **Analytics Dashboard:** Aggregates order data to display Total Revenue, Most Frequently Ordered Product, Highest Rated Product, and Remaining Stock.
- **Data Persistence:** Saves order session history to a text file (`orders_report.txt`) in append mode.
- **Robust Exception Handling:** Defends against bad user input (like entering text when a number is expected) using `try-except` blocks and displays human-readable error popups.

## Requirements

- **Python 3.x**
- No external dependencies or packages are required! The system strictly uses Python's standard libraries (`tkinter`, `math`, `sys`).

## How to Run

1. Open your terminal or command prompt.
2. Navigate to the project directory:
   ```bash
   cd /path/to/E-Commerce_System
   ```
3. Run the python script:
   ```bash
   python3 ecommerce.py
   ```
4. The GUI window will open automatically. Use the left navigation panel to interact with the system!

## Usage Guide

1. **Display Catalog:** View the current list of products, prices, and available stock.
2. **Place Order:** Enter a Product ID (e.g., `E101`), the quantity you wish to buy, and a rating for your experience.
3. **View Analytics:** After placing **at least 3 successful orders**, click here to view the session's overall generated revenue, top products, and remaining stock.
4. **Save Report:** Export your current session's orders to `orders_report.txt`. This will also clear the active memory to prevent duplicate saving.
5. **Exit:** Safely close the application.
