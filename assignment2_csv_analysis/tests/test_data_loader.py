"""
Unit tests for data_loader module.
Tests data loading, validation, and parsing functions.
"""

import unittest
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from data_loader import validate_row, parse_row, is_valid_date


class TestDataLoader(unittest.TestCase):
    """Test cases for data loading and validation."""
    
    @classmethod
    def setUpClass(cls):
        """Print test header."""
        print("\n" + "="*80)
        print("   DATA VALIDATION TESTS")
        print("="*80 + "\n")
    
    def test_valid_date(self):
        """Test date validation with valid format."""
        print("\n" + "-"*80)
        print("TEST: Valid Date Format")
        print("-"*80)
        self.assertTrue(is_valid_date('01/15/2023'))
        self.assertTrue(is_valid_date('12/31/2023'))
        print("✓ PASSED: Date validation working correctly")
        print("-"*80)
    
    def test_invalid_date(self):
        """Test date validation with invalid format."""
        print("\n" + "-"*80)
        print("TEST: Invalid Date Format")
        print("-"*80)
        self.assertFalse(is_valid_date('2023-01-15'))
        self.assertFalse(is_valid_date('invalid'))
        self.assertFalse(is_valid_date(''))
        print("✓ PASSED: Invalid dates rejected correctly")
        print("-"*80)
    
    def test_validate_valid_row(self):
        """Test validation of a valid row."""
        print("\n" + "-"*80)
        print("TEST: Valid Row Validation")
        print("-"*80)
        row = {
            'OrderID': 'ORD0001',
            'Date': '01/15/2023',
            'Region': 'East',
            'Product': 'Laptop',
            'Quantity': '5',
            'UnitPrice': '999.99',
            'Discount': '0.10',
            'TotalOrderValue': '4499.96'
        }
        is_valid, error = validate_row(row)
        self.assertTrue(is_valid)
        self.assertEqual(error, "")
        print("✓ PASSED: Valid row accepted")
        print("-"*80)
    
    def test_validate_empty_order_id(self):
        """Test validation fails with empty OrderID."""
        print("\n" + "-"*80)
        print("TEST: Empty OrderID Validation")
        print("-"*80)
        row = {
            'OrderID': '',
            'Date': '01/15/2023',
            'Region': 'East',
            'Product': 'Laptop',
            'Quantity': '5',
            'UnitPrice': '999.99',
            'Discount': '0.10',
            'TotalOrderValue': '4499.96'
        }
        is_valid, error = validate_row(row)
        self.assertFalse(is_valid)
        self.assertIn('OrderID', error)
        print("✓ PASSED: Empty OrderID rejected")
        print("-"*80)
    
    def test_validate_invalid_quantity(self):
        """Test validation fails with zero quantity."""
        print("\n" + "-"*80)
        print("TEST: Zero Quantity Validation")
        print("-"*80)
        row = {
            'OrderID': 'ORD0001',
            'Date': '01/15/2023',
            'Region': 'East',
            'Product': 'Laptop',
            'Quantity': '0',
            'UnitPrice': '999.99',
            'Discount': '0.10',
            'TotalOrderValue': '4499.96'
        }
        is_valid, error = validate_row(row)
        self.assertFalse(is_valid)
        self.assertIn('Quantity', error)
        print("✓ PASSED: Zero quantity rejected")
        print("-"*80)
    
    def test_validate_negative_unit_price(self):
        """Test validation fails with negative unit price."""
        print("=== Test: Negative Price Validation ===")
        row = {
            'OrderID': 'ORD0001',
            'Date': '01/15/2023',
            'Region': 'East',
            'Product': 'Laptop',
            'Quantity': '5',
            'UnitPrice': '-100',
            'Discount': '0.10',
            'TotalOrderValue': '4499.96'
        }
        is_valid, error = validate_row(row)
        self.assertFalse(is_valid)
        self.assertIn('UnitPrice', error)
        print("✓ PASSED: Negative price rejected")
        print("-"*80)
    
    def test_parse_row(self):
        """Test row parsing with type conversion."""
        print("\n" + "-"*80)
        print("TEST: Row Parsing & Type Conversion")
        print("-"*80)
        row = {
            'OrderID': 'ORD0001',
            'Date': '01/15/2023',
            'Region': 'East',
            'Product': 'Laptop',
            'Quantity': '5',
            'UnitPrice': '999.99',
            'Discount': '0.10',
            'TotalOrderValue': '4499.96'
        }
        parsed = parse_row(row)
        
        self.assertEqual(parsed['order_id'], 'ORD0001')
        self.assertEqual(parsed['region'], 'East')
        self.assertEqual(parsed['quantity'], 5)
        self.assertAlmostEqual(parsed['unit_price'], 999.99)
        self.assertAlmostEqual(parsed['discount'], 0.10)
        self.assertIsInstance(parsed['quantity'], int)
        self.assertIsInstance(parsed['unit_price'], float)
        print("✓ PASSED: Row parsed with correct types")
        print("-"*80)
    
    @classmethod
    def tearDownClass(cls):
        """Print test summary."""
        print("\n" + "="*80)
        print("   VALIDATION TESTS COMPLETED SUCCESSFULLY")
        print("="*80 + "\n")


if __name__ == '__main__':
    unittest.main()
