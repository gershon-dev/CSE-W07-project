"""
E-Commerce Inventory and Sales Management System
CSE 111 Student Chosen Program

This program helps small business owners manage their e-commerce 
inventory and sales data.
"""

import csv
import datetime
import math


def calculate_total_price(quantity, unit_price, tax_rate):
    """
    Calculate the total price including tax.
    
    Parameters:
        quantity: Number of items
        unit_price: Price per item
        tax_rate: Tax rate as a decimal (e.g., 0.08 for 8%)
    Returns:
        Total price including tax
    """
    subtotal = quantity * unit_price
    tax = subtotal * tax_rate
    total = subtotal + tax
    return round(total, 2)


def calculate_profit_margin(selling_price, cost_price):
    """
    Calculate profit margin percentage.
    
    Parameters:
        selling_price: Price at which item is sold
        cost_price: Cost to acquire the item
    Returns:
        Profit margin as a percentage
    """
    if cost_price == 0:
        return 0.0
    profit = selling_price - cost_price
    margin = (profit / cost_price) * 100
    return round(margin, 2)


def check_low_stock(current_quantity, minimum_threshold):
    """
    Check if stock level is below minimum threshold.
    
    Parameters:
        current_quantity: Current stock level
        minimum_threshold: Minimum acceptable stock level
    Returns:
        True if stock is low, False otherwise
    """
    return current_quantity < minimum_threshold


def apply_discount(original_price, discount_percentage):
    """
    Calculate price after applying a discount.
    
    Parameters:
        original_price: Original price before discount
        discount_percentage: Discount as a percentage (e.g., 15 for 15%)
    Returns:
        Discounted price
    """
    discount_amount = original_price * (discount_percentage / 100)
    final_price = original_price - discount_amount
    return round(final_price, 2)


def calculate_sales_tax(subtotal, tax_rate):
    """
    Calculate sales tax amount.
    
    Parameters:
        subtotal: Pre-tax amount
        tax_rate: Tax rate as a decimal (e.g., 0.08 for 8%)
    Returns:
        Tax amount
    """
    tax = subtotal * tax_rate
    return round(tax, 2)


def find_product_by_id(product_list, product_id):
    """
    Search for a product by its ID.
    
    Parameters:
        product_list: List of product dictionaries
        product_id: ID of product to find
    Returns:
        Product dictionary if found, None otherwise
    """
    for product in product_list:
        if product['id'] == product_id:
            return product
    return None


def calculate_inventory_value(product_list):
    """
    Calculate total value of all inventory.
    
    Parameters:
        product_list: List of product dictionaries with 'quantity' and 'cost_price'
    Returns:
        Total inventory value
    """
    total_value = 0
    for product in product_list:
        value = product['quantity'] * product['cost_price']
        total_value += value
    return round(total_value, 2)


def filter_products_by_category(product_list, category):
    """
    Filter products by category.
    
    Parameters:
        product_list: List of product dictionaries
        category: Category name to filter by
    Returns:
        List of products in the specified category
    """
    filtered = []
    for product in product_list:
        if product['category'].lower() == category.lower():
            filtered.append(product)
    return filtered


def get_top_selling_products(sales_data, n):
    """
    Get the top n best-selling products.
    
    Parameters:
        sales_data: List of sale dictionaries with 'product_id' and 'quantity'
        n: Number of top products to return
    Returns:
        List of tuples (product_id, total_quantity) sorted by quantity
    """
    # Count quantities sold for each product
    product_totals = {}
    for sale in sales_data:
        product_id = sale['product_id']
        quantity = sale['quantity']
        if product_id in product_totals:
            product_totals[product_id] += quantity
        else:
            product_totals[product_id] = quantity
    
    # Sort by quantity and return top n
    sorted_products = sorted(product_totals.items(), 
                            key=lambda x: x[1], 
                            reverse=True)
    return sorted_products[:n]


def calculate_revenue_for_period(sales_data, start_date, end_date):
    """
    Calculate total revenue for a date period.
    
    Parameters:
        sales_data: List of sale dictionaries with 'date' and 'total'
        start_date: Start date as string 'YYYY-MM-DD'
        end_date: End date as string 'YYYY-MM-DD'
    Returns:
        Total revenue for the period
    """
    total_revenue = 0
    start = datetime.datetime.strptime(start_date, '%Y-%m-%d').date()
    end = datetime.datetime.strptime(end_date, '%Y-%m-%d').date()
    
    for sale in sales_data:
        sale_date = datetime.datetime.strptime(sale['date'], '%Y-%m-%d').date()
        if start <= sale_date <= end:
            total_revenue += sale['total']
    
    return round(total_revenue, 2)


def display_menu():
    """Display the main menu options."""
    print("\n" + "="*50)
    print("E-Commerce Inventory & Sales Management")
    print("="*50)
    print("1. View Inventory")
    print("2. Add Product")
    print("3. Process Sale")
    print("4. View Sales Report")
    print("5. Check Low Stock")
    print("6. Exit")
    print("="*50)


def get_user_choice():
    """
    Get and validate user menu selection.
    
    Returns:
        Valid menu choice as integer
    """
    while True:
        try:
            choice = int(input("Enter your choice (1-6): "))
            if 1 <= choice <= 6:
                return choice
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def load_sample_data():
    """
    Load sample product and sales data for demonstration.
    
    Returns:
        Tuple of (product_list, sales_data)
    """
    products = [
        {'id': 'P001', 'name': 'Laptop', 'category': 'Electronics', 
         'quantity': 15, 'cost_price': 500.00, 'selling_price': 799.99, 'min_stock': 5},
        {'id': 'P002', 'name': 'Mouse', 'category': 'Electronics', 
         'quantity': 50, 'cost_price': 10.00, 'selling_price': 24.99, 'min_stock': 20},
        {'id': 'P003', 'name': 'Keyboard', 'category': 'Electronics', 
         'quantity': 3, 'cost_price': 25.00, 'selling_price': 49.99, 'min_stock': 10},
        {'id': 'P004', 'name': 'Monitor', 'category': 'Electronics', 
         'quantity': 8, 'cost_price': 150.00, 'selling_price': 299.99, 'min_stock': 5},
        {'id': 'P005', 'name': 'Webcam', 'category': 'Electronics', 
         'quantity': 25, 'cost_price': 30.00, 'selling_price': 59.99, 'min_stock': 10}
    ]
    
    sales = [
        {'product_id': 'P001', 'quantity': 2, 'date': '2024-01-15', 'total': 1599.98},
        {'product_id': 'P002', 'quantity': 10, 'date': '2024-01-16', 'total': 249.90},
        {'product_id': 'P001', 'quantity': 3, 'date': '2024-01-17', 'total': 2399.97},
        {'product_id': 'P003', 'quantity': 5, 'date': '2024-01-18', 'total': 249.95},
        {'product_id': 'P004', 'quantity': 2, 'date': '2024-01-19', 'total': 599.98},
        {'product_id': 'P002', 'quantity': 8, 'date': '2024-01-20', 'total': 199.92},
        {'product_id': 'P005', 'quantity': 4, 'date': '2024-01-21', 'total': 239.96}
    ]
    
    return products, sales


def display_inventory_report(product_list):
    """Display current inventory status."""
    print("\n" + "="*80)
    print("INVENTORY REPORT")
    print("="*80)
    print(f"{'ID':<8} {'Name':<15} {'Category':<15} {'Qty':<6} {'Cost':<10} {'Price':<10} {'Margin':<10}")
    print("-"*80)
    
    for product in product_list:
        margin = calculate_profit_margin(product['selling_price'], product['cost_price'])
        print(f"{product['id']:<8} {product['name']:<15} {product['category']:<15} "
              f"{product['quantity']:<6} ${product['cost_price']:<9.2f} "
              f"${product['selling_price']:<9.2f} {margin:<9.2f}%")
    
    total_value = calculate_inventory_value(product_list)
    print("-"*80)
    print(f"Total Inventory Value: ${total_value:,.2f}")
    print("="*80)


def display_sales_report(sales_data, product_list):
    """Display sales summary and statistics."""
    print("\n" + "="*60)
    print("SALES REPORT")
    print("="*60)
    
    # Calculate total revenue
    total_revenue = sum(sale['total'] for sale in sales_data)
    print(f"Total Revenue: ${total_revenue:,.2f}")
    print(f"Number of Transactions: {len(sales_data)}")
    
    # Show top selling products
    print("\nTop 3 Best-Selling Products:")
    print("-"*60)
    top_products = get_top_selling_products(sales_data, 3)
    for i, (product_id, quantity) in enumerate(top_products, 1):
        product = find_product_by_id(product_list, product_id)
        product_name = product['name'] if product else 'Unknown'
        print(f"{i}. {product_name} (ID: {product_id}) - {quantity} units sold")
    
    print("="*60)


def check_and_display_low_stock(product_list):
    """Check and display products with low stock."""
    print("\n" + "="*60)
    print("LOW STOCK ALERT")
    print("="*60)
    
    low_stock_items = []
    for product in product_list:
        if check_low_stock(product['quantity'], product['min_stock']):
            low_stock_items.append(product)
    
    if low_stock_items:
        print(f"{'ID':<8} {'Name':<15} {'Current':<10} {'Minimum':<10} {'Status':<15}")
        print("-"*60)
        for product in low_stock_items:
            print(f"{product['id']:<8} {product['name']:<15} {product['quantity']:<10} "
                  f"{product['min_stock']:<10} {'⚠ LOW STOCK':<15}")
        print("="*60)
        print(f"Total items needing restock: {len(low_stock_items)}")
    else:
        print("All products are adequately stocked!")
    
    print("="*60)


def main():
    """Main function to coordinate program flow."""
    print("Welcome to E-Commerce Inventory & Sales Management System")
    
    # Load sample data
    products, sales = load_sample_data()
    
    # Main program loop
    while True:
        display_menu()
        choice = get_user_choice()
        
        if choice == 1:
            display_inventory_report(products)
        elif choice == 2:
            print("\n[Feature: Add Product - Demo Mode]")
            print("In full version, you would enter product details here.")
        elif choice == 3:
            print("\n[Feature: Process Sale - Demo Mode]")
            print("In full version, you would record a sale here.")
            # Demo: Calculate a sample sale
            sample_total = calculate_total_price(2, 799.99, 0.08)
            print(f"Sample calculation: 2 laptops at $799.99 with 8% tax = ${sample_total}")
        elif choice == 4:
            display_sales_report(sales, products)
        elif choice == 5:
            check_and_display_low_stock(products)
        elif choice == 6:
            print("\nThank you for using the Inventory Management System!")
            print("Goodbye!")
            break


# Run the program
if __name__ == "__main__":
    main()
