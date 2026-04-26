"""
Simple Test Runner for E-Commerce Inventory and Sales Management System
This file runs the tests without requiring pytest installation.
"""

from inventory_sales import (
    calculate_total_price,
    calculate_profit_margin,
    check_low_stock,
    apply_discount,
    calculate_sales_tax,
    find_product_by_id,
    calculate_inventory_value,
    filter_products_by_category,
    get_top_selling_products,
    calculate_revenue_for_period
)


def run_test(test_name, test_function):
    """Run a single test function and report results."""
    try:
        test_function()
        print(f"✓ {test_name} PASSED")
        return True
    except AssertionError as e:
        print(f"✗ {test_name} FAILED: {e}")
        return False
    except Exception as e:
        print(f"✗ {test_name} ERROR: {e}")
        return False


def test_calculate_total_price():
    """Test total price calculation with various quantities and tax rates."""
    assert calculate_total_price(2, 100.00, 0.08) == 216.00
    assert calculate_total_price(1, 50.00, 0.08) == 54.00
    assert calculate_total_price(3, 25.50, 0.10) == 84.15
    assert calculate_total_price(5, 10.00, 0.10) == 55.00
    assert calculate_total_price(4, 20.00, 0.00) == 80.00
    assert calculate_total_price(1, 99.99, 0.00) == 99.99


def test_calculate_profit_margin():
    """Test profit margin calculation with different price combinations."""
    assert calculate_profit_margin(100.00, 50.00) == 100.00
    assert calculate_profit_margin(150.00, 100.00) == 50.00
    assert calculate_profit_margin(110.00, 100.00) == 10.00
    assert calculate_profit_margin(75.00, 50.00) == 50.00
    assert calculate_profit_margin(100.00, 0) == 0.0
    assert calculate_profit_margin(50.00, 50.00) == 0.00


def test_check_low_stock():
    """Test low stock detection with various quantity thresholds."""
    assert check_low_stock(5, 10) == True
    assert check_low_stock(0, 5) == True
    assert check_low_stock(10, 10) == False
    assert check_low_stock(15, 10) == False
    assert check_low_stock(1, 2) == True
    assert check_low_stock(100, 50) == False


def test_apply_discount():
    """Test discount calculation with different percentages."""
    assert apply_discount(100.00, 10) == 90.00
    assert apply_discount(100.00, 25) == 75.00
    assert apply_discount(50.00, 20) == 40.00
    assert apply_discount(200.00, 15) == 170.00
    assert apply_discount(100.00, 0) == 100.00
    assert apply_discount(75.50, 50) == 37.75


def test_calculate_sales_tax():
    """Test tax calculation with different rates and amounts."""
    assert calculate_sales_tax(100.00, 0.08) == 8.00
    assert calculate_sales_tax(250.00, 0.08) == 20.00
    assert calculate_sales_tax(50.00, 0.10) == 5.00
    assert calculate_sales_tax(123.45, 0.10) == 12.35
    assert calculate_sales_tax(100.00, 0.00) == 0.00
    assert calculate_sales_tax(200.00, 0.15) == 30.00


def test_find_product_by_id():
    """Test product search functionality with valid and invalid IDs."""
    products = [
        {'id': 'P001', 'name': 'Laptop', 'price': 799.99},
        {'id': 'P002', 'name': 'Mouse', 'price': 24.99},
        {'id': 'P003', 'name': 'Keyboard', 'price': 49.99}
    ]
    
    product1 = find_product_by_id(products, 'P001')
    assert product1 is not None
    assert product1['name'] == 'Laptop'
    
    product2 = find_product_by_id(products, 'P002')
    assert product2 is not None
    assert product2['name'] == 'Mouse'
    
    product_none = find_product_by_id(products, 'P999')
    assert product_none is None
    
    assert find_product_by_id([], 'P001') is None


def test_calculate_inventory_value():
    """Test total inventory value calculation."""
    products1 = [
        {'id': 'P001', 'quantity': 10, 'cost_price': 50.00},
        {'id': 'P002', 'quantity': 5, 'cost_price': 100.00}
    ]
    assert calculate_inventory_value(products1) == 1000.00
    
    products2 = [
        {'id': 'P001', 'quantity': 20, 'cost_price': 25.00},
        {'id': 'P002', 'quantity': 10, 'cost_price': 30.00},
        {'id': 'P003', 'quantity': 5, 'cost_price': 40.00}
    ]
    assert calculate_inventory_value(products2) == 1000.00
    
    assert calculate_inventory_value([]) == 0.00
    
    products3 = [{'id': 'P001', 'quantity': 8, 'cost_price': 75.50}]
    assert calculate_inventory_value(products3) == 604.00


def test_filter_products_by_category():
    """Test category filtering with various product lists."""
    products = [
        {'id': 'P001', 'name': 'Laptop', 'category': 'Electronics'},
        {'id': 'P002', 'name': 'Desk', 'category': 'Furniture'},
        {'id': 'P003', 'name': 'Mouse', 'category': 'Electronics'},
        {'id': 'P004', 'name': 'Chair', 'category': 'Furniture'}
    ]
    
    electronics = filter_products_by_category(products, 'Electronics')
    assert len(electronics) == 2
    assert electronics[0]['name'] == 'Laptop'
    assert electronics[1]['name'] == 'Mouse'
    
    furniture = filter_products_by_category(products, 'Furniture')
    assert len(furniture) == 2
    assert furniture[0]['name'] == 'Desk'
    
    electronics_lower = filter_products_by_category(products, 'electronics')
    assert len(electronics_lower) == 2
    
    clothing = filter_products_by_category(products, 'Clothing')
    assert len(clothing) == 0


def test_get_top_selling_products():
    """Test identification of best-selling products."""
    sales1 = [
        {'product_id': 'P001', 'quantity': 10},
        {'product_id': 'P002', 'quantity': 5},
        {'product_id': 'P001', 'quantity': 8},
        {'product_id': 'P003', 'quantity': 15}
    ]
    
    top_2 = get_top_selling_products(sales1, 2)
    assert len(top_2) == 2
    assert top_2[0] == ('P001', 18)
    assert top_2[1] == ('P003', 15)
    
    top_3 = get_top_selling_products(sales1, 3)
    assert len(top_3) == 3
    assert top_3[2] == ('P002', 5)
    
    sales2 = [
        {'product_id': 'P001', 'quantity': 5},
        {'product_id': 'P002', 'quantity': 12},
        {'product_id': 'P003', 'quantity': 3},
        {'product_id': 'P002', 'quantity': 8}
    ]
    top_1 = get_top_selling_products(sales2, 1)
    assert top_1[0] == ('P002', 20)


def test_calculate_revenue_for_period():
    """Test revenue calculation for different date ranges."""
    sales = [
        {'date': '2024-01-15', 'total': 100.00},
        {'date': '2024-01-20', 'total': 150.00},
        {'date': '2024-01-25', 'total': 200.00},
        {'date': '2024-02-10', 'total': 300.00}
    ]
    
    jan_revenue = calculate_revenue_for_period(sales, '2024-01-01', '2024-01-31')
    assert jan_revenue == 450.00
    
    mid_jan = calculate_revenue_for_period(sales, '2024-01-20', '2024-01-25')
    assert mid_jan == 350.00
    
    feb_revenue = calculate_revenue_for_period(sales, '2024-02-01', '2024-02-28')
    assert feb_revenue == 300.00
    
    no_sales = calculate_revenue_for_period(sales, '2024-03-01', '2024-03-31')
    assert no_sales == 0.00


def main():
    """Run all tests and report results."""
    print("="*70)
    print("Running Tests for E-Commerce Inventory & Sales Management System")
    print("="*70)
    print()
    
    tests = [
        ("test_calculate_total_price", test_calculate_total_price),
        ("test_calculate_profit_margin", test_calculate_profit_margin),
        ("test_check_low_stock", test_check_low_stock),
        ("test_apply_discount", test_apply_discount),
        ("test_calculate_sales_tax", test_calculate_sales_tax),
        ("test_find_product_by_id", test_find_product_by_id),
        ("test_calculate_inventory_value", test_calculate_inventory_value),
        ("test_filter_products_by_category", test_filter_products_by_category),
        ("test_get_top_selling_products", test_get_top_selling_products),
        ("test_calculate_revenue_for_period", test_calculate_revenue_for_period),
    ]
    
    passed = 0
    failed = 0
    
    for test_name, test_func in tests:
        if run_test(test_name, test_func):
            passed += 1
        else:
            failed += 1
        print()
    
    print("="*70)
    print(f"Test Results: {passed} passed, {failed} failed out of {len(tests)} tests")
    print("="*70)
    
    if failed == 0:
        print("\n🎉 All tests passed successfully!")
    else:
        print(f"\n⚠ {failed} test(s) failed. Please review the errors above.")


if __name__ == "__main__":
    main()
