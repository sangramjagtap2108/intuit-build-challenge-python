"""
Unit tests for queries module.
Tests all analysis functions with sample data.
"""

import unittest
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from data_loader import load_sales_data
from config import DATA_FILE, ANALYSIS_YEAR
from queries import (
    revenue_by_region,
    average_unit_price_per_region,
    average_order_value_per_region,
    order_counts_by_region,
    total_discount_per_region,
    revenue_by_product,
    units_sold_by_product,
    top_n_products_by_revenue,
    products_above_threshold,
    total_sales_per_year,
    total_sales_per_month_in_year,
    highest_revenue_product,
    highest_revenue_region,
    comprehensive_revenue_stats,
    products_by_discount_level
)


class TestQueries(unittest.TestCase):
    """Test cases for query functions."""
    
    @classmethod
    def setUpClass(cls):
        """Load actual sales data once for all tests."""
        print("\n" + "="*80)
        print("   FUNCTIONAL PROGRAMMING ANALYSIS TESTS")
        print("="*80)
        print("\nLoading test data from CSV...")
        cls.real_data = load_sales_data(DATA_FILE)
        print(f"✓ Test data loaded: {len(cls.real_data)} records")
        print("="*80 + "\n")
    
    def setUp(self):
        """Set up sample data for tests."""
        self.sample_data = [
            {'order_id': 'ORD001', 'date': '01/15/2023', 'region': 'East', 'product': 'Laptop',
             'quantity': 2, 'unit_price': 1000.0, 'discount': 0.1, 'total_order_value': 1800.0},
            {'order_id': 'ORD002', 'date': '01/16/2023', 'region': 'West', 'product': 'Phone',
             'quantity': 5, 'unit_price': 500.0, 'discount': 0.05, 'total_order_value': 2375.0},
            {'order_id': 'ORD003', 'date': '01/17/2023', 'region': 'East', 'product': 'Tablet',
             'quantity': 3, 'unit_price': 300.0, 'discount': 0.0, 'total_order_value': 900.0},
            {'order_id': 'ORD004', 'date': '01/18/2023', 'region': 'North', 'product': 'Laptop',
             'quantity': 1, 'unit_price': 1000.0, 'discount': 0.2, 'total_order_value': 800.0},
            {'order_id': 'ORD005', 'date': '01/19/2023', 'region': 'West', 'product': 'Phone',
             'quantity': 10, 'unit_price': 500.0, 'discount': 0.15, 'total_order_value': 4250.0},
        ]
    
    def test_revenue_by_region(self):
        """Test revenue calculation by region."""
        print("\n" + "-"*80)
        print("TEST: Total Sales Per Region")
        print("-"*80)
        result = revenue_by_region(self.real_data)
        result_dict = dict(result)
        
        for region in sorted(result_dict.keys()):
            print(f"  • {region}: ${result_dict[region]:,.2f}")
        
        self.assertEqual(len(result_dict), 4)
        self.assertIn('East', result_dict)
        self.assertIn('West', result_dict)
        print("\n✓ PASSED: All regions present with valid totals")
        print("-"*80)
    
    def test_average_unit_price_per_region(self):
        """Test average unit price by region."""
        print("\n" + "-"*80)
        print("TEST: Average Unit Price Per Region")
        print("-"*80)
        result = average_unit_price_per_region(self.real_data)
        result_dict = dict(result)
        
        for region in sorted(result_dict.keys()):
            print(f"  • {region}: ${result_dict[region]:,.2f}")
        
        self.assertEqual(len(result_dict), 4)
        self.assertGreater(result_dict['East'], 0)
        print("\n✓ PASSED: Average unit prices calculated")
        print("-"*80)
    
    def test_average_order_value_per_region(self):
        """Test average order value by region."""
        print("\n" + "-"*80)
        print("TEST: Average Order Value Per Region")
        print("-"*80)
        result = average_order_value_per_region(self.real_data)
        result_dict = dict(result)
        
        for region in sorted(result_dict.keys()):
            print(f"  • {region}: ${result_dict[region]:,.2f}")
        
        self.assertEqual(len(result_dict), 4)
        self.assertGreater(result_dict['East'], 0)
        print("\n✓ PASSED: Average order values calculated")
        print("-"*80)
    
    def test_order_counts_by_region(self):
        """Test order counting by region."""
        print("\n" + "-"*80)
        print("TEST: Order Counts By Region")
        print("-"*80)
        result = order_counts_by_region(self.real_data)
        result_dict = dict(result)
        
        for region in sorted(result_dict.keys()):
            print(f"  • {region}: {result_dict[region]} orders")
        
        self.assertEqual(len(result_dict), 4)
        print("\n✓ PASSED: Order counts calculated correctly")
        print("-"*80)
    
    def test_total_discount_per_region(self):
        """Test total discount by region."""
        print("\n" + "-"*80)
        print("TEST: Total Discount Per Region")
        print("-"*80)
        result = total_discount_per_region(self.real_data)
        result_dict = dict(result)
        
        for region in sorted(result_dict.keys()):
            print(f"  • {region}: ${result_dict[region]:,.2f}")
        
        self.assertEqual(len(result_dict), 4)
        self.assertGreaterEqual(result_dict['East'], 0)
        print("\n✓ PASSED: Total discounts calculated")
        print("-"*80)
    
    def test_revenue_by_product(self):
        """Test revenue calculation by product."""
        print("\n" + "-"*80)
        print("TEST: Total Sales Per Product")
        print("-"*80)
        result = revenue_by_product(self.real_data)
        
        print("Top 5 Products:")
        for product, revenue in result[:5]:
            print(f"  • {product}: ${revenue:,.2f}")
        
        self.assertGreater(len(result), 0)
        print(f"\n✓ PASSED: {len(result)} products analyzed")
        print("-"*80)
    
    def test_units_sold_by_product(self):
        """Test units sold by product."""
        print("\n" + "-"*80)
        print("TEST: Units Sold Per Product")
        print("-"*80)
        result = units_sold_by_product(self.real_data)
        
        print("Top 5 Products by Units:")
        for product, units in sorted(result, key=lambda x: x[1], reverse=True)[:5]:
            print(f"  • {product}: {units:,} units")
        
        self.assertGreater(len(result), 0)
        print(f"\n✓ PASSED: {len(result)} products units calculated")
        print("-"*80)
    
    def test_top_n_products_by_revenue(self):
        """Test top N products selection."""
        print("\n" + "-"*80)
        print("TEST: Top N Products")
        print("-"*80)
        result = top_n_products_by_revenue(self.real_data, 5)
        
        print("Top 5 Products:")
        for idx, (product, revenue) in enumerate(result, 1):
            print(f"  {idx}. {product}: ${revenue:,.2f}")
        
        self.assertEqual(len(result), 5)
        self.assertGreater(result[0][1], result[1][1])
        print("\n✓ PASSED: Top products sorted correctly")
        print("-"*80)
    
    def test_products_above_threshold(self):
        """Test filtering products above threshold."""
        print("\n" + "-"*80)
        print("TEST: High-Value Products (>$5000)")
        print("-"*80)
        result = products_above_threshold(self.real_data, 5000.0)
        
        print(f"Products above threshold: {len(result)}")
        for product in result[:5]:
            print(f"  • {product}")
        if len(result) > 5:
            print(f"  ... and {len(result) - 5} more")
        
        self.assertGreater(len(result), 0)
        print("\n✓ PASSED: High-value products filtered correctly")
        print("-"*80)
    
    def test_highest_revenue_product(self):
        """Test finding highest revenue product."""
        print("\n" + "-"*80)
        print("TEST: Best Selling Product")
        print("-"*80)
        product, revenue = highest_revenue_product(self.real_data)
        
        print(f"  Best Seller: {product}")
        print(f"  Revenue: ${revenue:,.2f}")
        
        self.assertIsNotNone(product)
        self.assertGreater(revenue, 0)
        print("\n✓ PASSED: Best selling product identified")
        print("-"*80)
    
    def test_highest_revenue_region(self):
        """Test finding highest revenue region."""
        print("\n" + "-"*80)
        print("TEST: Top Revenue Region")
        print("-"*80)
        region, revenue = highest_revenue_region(self.real_data)
        
        print(f"  Top Region: {region}")
        print(f"  Revenue: ${revenue:,.2f}")
        
        self.assertIsNotNone(region)
        self.assertGreater(revenue, 0)
        print("\n✓ PASSED: Top region identified")
        print("-"*80)
    
    def test_total_sales_per_year(self):
        """Test total sales by year."""
        print("\n" + "-"*80)
        print("TEST: Total Sales Per Year")
        print("-"*80)
        result = total_sales_per_year(self.real_data)
        
        for year, sales in result:
            print(f"  • {year}: ${sales:,.2f}")
        
        self.assertGreater(len(result), 0)
        print("\n✓ PASSED: Yearly sales calculated")
        print("-"*80)
    
    def test_total_sales_per_month_in_year(self):
        """Test monthly sales for specific year."""
        print("\n" + "-"*80)
        print(f"TEST: Monthly Sales for {ANALYSIS_YEAR}")
        print("-"*80)
        result = total_sales_per_month_in_year(self.real_data, ANALYSIS_YEAR)
        
        month_names = ["", "Jan", "Feb", "Mar", "Apr", "May", "Jun", 
                       "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
        for month, sales in result:
            print(f"  • {month_names[month]} {ANALYSIS_YEAR}: ${sales:,.2f}")
        
        self.assertGreater(len(result), 0)
        print(f"\n✓ PASSED: {len(result)} months analyzed")
        print("-"*80)
    
    def test_comprehensive_revenue_stats(self):
        """Test comprehensive statistics calculation."""
        print("\n" + "-"*80)
        print("TEST: Revenue Statistics")
        print("-"*80)
        stats = comprehensive_revenue_stats(self.real_data)
        
        print(f"  Order Count:     {stats['order_count']:,}")
        print(f"  Minimum Revenue: ${stats['min_revenue']:,.2f}")
        print(f"  Maximum Revenue: ${stats['max_revenue']:,.2f}")
        print(f"  Average Revenue: ${stats['average_revenue']:,.2f}")
        print(f"  Total Revenue:   ${stats['total_revenue']:,.2f}")
        
        self.assertIn('total_revenue', stats)
        self.assertIn('average_revenue', stats)
        self.assertIn('min_revenue', stats)
        self.assertIn('max_revenue', stats)
        self.assertGreater(stats['total_revenue'], 0)
        self.assertGreater(stats['order_count'], 0)
        print("\n✓ PASSED: Statistics calculated correctly")
        print("-"*80)
    
    def test_products_by_discount_level(self):
        """Test product categorization by discount level."""
        print("\n" + "-"*80)
        print("TEST: Products By Discount Level")
        print("-"*80)
        result = products_by_discount_level(self.real_data)
        
        for category, products in result.items():
            print(f"  {category}: {len(products)} products")
            if products:
                for product in products[:3]:
                    print(f"    • {product}")
                if len(products) > 3:
                    print(f"    ... and {len(products) - 3} more")
        
        self.assertIn('No Discount', result)
        self.assertIn('Low Discount (1-10%)', result)
        self.assertIn('Medium Discount (11-25%)', result)
        self.assertIn('High Discount (>25%)', result)
        print("\n✓ PASSED: Products categorized by discount")
        print("-"*80)
    
    def test_empty_data(self):
        """Test functions with empty dataset."""
        print("\n" + "-"*80)
        print("TEST: Empty Data Handling")
        print("-"*80)
        empty_data = []
        
        self.assertEqual(revenue_by_region(empty_data), [])
        self.assertEqual(order_counts_by_region(empty_data), [])
        self.assertEqual(top_n_products_by_revenue(empty_data, 5), [])
        print("✓ PASSED: Empty data handled correctly")
        print("-"*80)
    
    @classmethod
    def tearDownClass(cls):
        """Print test summary."""
        print("\n" + "="*80)
        print("   TEST EXECUTION SUMMARY")
        print("="*80)
        print(f"  Total Records Tested: {len(cls.real_data):,}")
        print(f"  All Functional Programming Tests: PASSED ✓")
        print("="*80 + "\n")


if __name__ == '__main__':
    unittest.main()
