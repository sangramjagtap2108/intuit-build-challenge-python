"""
Data loading module for CSV analysis.
Demonstrates functional programming with csv.DictReader and map().
Includes validation rules for data integrity.
"""

import csv
from typing import List, Dict, Tuple
from datetime import datetime


def is_valid_date(date_str: str) -> bool:
    """
    Pure function: Validate date format.
    Supports MM/DD/YYYY format.
    
    Args:
        date_str: Date string to validate
        
    Returns:
        True if valid date format
    """
    try:
        datetime.strptime(date_str, '%m/%d/%Y')
        return True
    except ValueError:
        return False


def validate_row(row: Dict[str, str]) -> Tuple[bool, str]:
    """
    Pure function: Validate a CSV row against business rules.
    
    Validation Rules:
    - OrderID: Non-null, non-empty
    - Date: Must match supported formats
    - Region: Non-null, non-empty
    - Product: Non-null, non-empty
    - Quantity: Must be positive (> 0)
    - UnitPrice: Must be non-negative (≥ 0)
    - Discount: Must be non-negative (≥ 0)
    - TotalOrderValue: Must be non-negative (≥ 0)
    
    Args:
        row: Dictionary with string values from CSV
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    # OrderID validation
    if not row.get('OrderID') or not row['OrderID'].strip():
        return (False, f"Invalid OrderID: {row.get('OrderID')}")
    
    # Date validation
    if not row.get('Date') or not is_valid_date(row['Date']):
        return (False, f"Invalid Date: {row.get('Date')}")
    
    # Region validation
    if not row.get('Region') or not row['Region'].strip():
        return (False, f"Invalid Region: {row.get('Region')}")
    
    # Product validation
    if not row.get('Product') or not row['Product'].strip():
        return (False, f"Invalid Product: {row.get('Product')}")
    
    # Quantity validation (must be positive)
    try:
        quantity = int(row['Quantity'])
        if quantity <= 0:
            return (False, f"Quantity must be positive: {quantity}")
    except (ValueError, KeyError):
        return (False, f"Invalid Quantity: {row.get('Quantity')}")
    
    # UnitPrice validation (must be non-negative)
    try:
        unit_price = float(row['UnitPrice'])
        if unit_price < 0:
            return (False, f"UnitPrice must be non-negative: {unit_price}")
    except (ValueError, KeyError):
        return (False, f"Invalid UnitPrice: {row.get('UnitPrice')}")
    
    # Discount validation (must be non-negative)
    try:
        discount = float(row['Discount'])
        if discount < 0:
            return (False, f"Discount must be non-negative: {discount}")
    except (ValueError, KeyError):
        return (False, f"Invalid Discount: {row.get('Discount')}")
    
    # TotalOrderValue validation (must be non-negative)
    try:
        total = float(row['TotalOrderValue'])
        if total < 0:
            return (False, f"TotalOrderValue must be non-negative: {total}")
    except (ValueError, KeyError):
        return (False, f"Invalid TotalOrderValue: {row.get('TotalOrderValue')}")
    
    return (True, "")


def parse_row(row: Dict[str, str]) -> Dict:
    """
    Pure function: Parse and type-convert a validated CSV row.
    
    Args:
        row: Dictionary with string values from CSV
        
    Returns:
        Dictionary with properly typed values
    """
    return {
        'order_id': row['OrderID'],
        'date': row['Date'],
        'region': row['Region'],
        'product': row['Product'],
        'quantity': int(row['Quantity']),
        'unit_price': float(row['UnitPrice']),
        'discount': float(row['Discount']),
        'total_order_value': float(row['TotalOrderValue'])
    }


def load_sales_data(filename: str, validate: bool = True) -> List[Dict]:
    """
    Load sales data from CSV file using functional approach.
    Uses csv.DictReader + map() + filter() for functional transformation.
    
    Args:
        filename: Path to CSV file
        validate: Whether to validate rows (default: True)
        
    Returns:
        List of valid sales records as dictionaries
        
    Raises:
        FileNotFoundError: If CSV file doesn't exist
        csv.Error: If CSV format is invalid
    """
    try:
        # Open file using 'with' statement (automatically handles closing)
        with open(filename, 'r') as file:
            # Use csv.DictReader to parse CSV into dictionaries
            reader = csv.DictReader(file)
            
            if validate:
                # Functional pipeline: read -> validate -> filter valid -> parse
                # Step 1: Filter rows using lambda to keep only valid rows
                valid_rows = filter(
                    lambda row: validate_row(row)[0],  # Returns True if row is valid
                    reader
                )
                # Step 2: Map each valid row to parsed format with proper types
                return list(map(parse_row, valid_rows))
            else:
                # Direct parse without validation (for trusted data sources)
                return list(map(parse_row, reader))
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found")
        raise
    except csv.Error as e:
        print(f"Error reading CSV file: {e}")
        raise
    except Exception as e:
        print(f"Unexpected error loading data: {e}")
        raise


def get_validation_errors(filename: str) -> List[Tuple[int, str]]:
    """
    Get all validation errors from CSV file.
    Useful for data quality reporting.
    
    Args:
        filename: Path to CSV file
        
    Returns:
        List of (row_number, error_message) tuples
    """
    errors = []
    try:
        # Open file and check each row for validation errors
        with open(filename, 'r') as file:
            reader = csv.DictReader(file)
            # Enumerate starting at 2 (row 1 is header)
            for idx, row in enumerate(reader, start=2):
                # Validate each row and collect errors
                is_valid, error_msg = validate_row(row)
                if not is_valid:
                    errors.append((idx, error_msg))
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found")
        return [(0, f"File not found: {filename}")]
    except Exception as e:
        print(f"Error validating file: {e}")
        return [(0, f"Error: {str(e)}")]
    
    return errors
