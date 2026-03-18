# E-Commerce Analytics System

A simple, interactive E-Commerce Order and Review Analytics System built with Python. Designed as a command-line interface (CLI) application!

## Features

This project demonstrates structured programming using Python fundamentals, data structures, and standard libraries:

- **Product Catalog (Dictionary):** Maintains products with their IDs, names, prices, and available stock.
- **Interactive CLI:** A 5-option menu system for interacting with the application.
- **Order Processing:** Calculates bills with conditional discounts (10% off for orders over ₹10,000) and handles stock deduction.
- **Analytics Dashboard:** Aggregates order data to display Total Revenue, Most Frequently Ordered Product, Highest Rated Product, and Remaining Stock.
- **Data Persistence:** Saves order session history to a text file (`orders_report.txt`) in append mode.
- **Robust Exception Handling:** Defends against bad user input (like entering text when a number is expected) using `try-except` blocks and displays clear error messages.

## Requirements

- **Python 3.x**
- No external dependencies or packages are required! The system strictly uses Python's standard libraries (`math`, `sys`).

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
4. Follow the interactive prompts to navigate the system!

## Usage Guide

1. **Display Catalog:** View the current list of products, prices, and available stock.
2. **Place Order:** Enter a Product ID (e.g., `E101`), the quantity you wish to buy, and a rating for your experience.
3. **View Analytics:** After placing **at least 3 successful orders**, view the session's overall generated revenue, top products, and remaining stock.
4. **Save Report:** Export your current session's orders to `orders_report.txt`. This will also clear the active memory to prevent duplicate saving.
5. **Exit:** Safely close the application.
