"""
Query functions for sales data analysis.
All functions use functional programming: map, filter, reduce, lambdas, groupby.
All functions are pure (no side effects).

Analysis Categories:
- Regional Analysis
- Product Analysis
- Temporal Analysis
- Top Performers
- Statistics
- Categorization
"""

from functools import reduce
from itertools import groupby
from typing import List, Dict, Tuple
from datetime import datetime


# ==================== REGIONAL ANALYSIS ====================

def revenue_by_region(sales_data: List[Dict]) -> List[Tuple[str, float]]:
    """
    Calculate total revenue by region using groupby + reduce.
    Demonstrates: itertools.groupby(), reduce(), lambda expressions
    
    Args:
        sales_data: List of sales records
        
    Returns:
        List of (region, total_revenue) tuples
    """
    # STEP 1: Sort data by region (required for groupby to work correctly)
    # Uses lambda to extract region as sort key
    sorted_data = sorted(sales_data, key=lambda s: s['region'])
    
    # STEP 2: Group by region and aggregate revenue using functional approach
    # - groupby() creates groups of consecutive items with same region
    # - map() transforms each group into (region, total_revenue) tuple
    # - reduce() sums all revenue values within each group
    return list(map(
        lambda group: (
            group[0],  # Extract region name (the key)
            # Use reduce + lambda to sum total_order_value for all sales in group
            reduce(lambda acc, sale: acc + sale['total_order_value'], group[1], 0.0)
        ),
        groupby(sorted_data, key=lambda s: s['region'])  # Group by region
    ))


def average_unit_price_per_region(sales_data: List[Dict]) -> List[Tuple[str, float]]:
    """
    Calculate average unit price per region using functional operations.
    
    Args:
        sales_data: List of sales records
        
    Returns:
        List of (region, avg_unit_price) tuples
    """
    sorted_data = sorted(sales_data, key=lambda s: s['region'])
    
    return list(map(
        lambda group: (
            group[0],
            sum(s['unit_price'] for s in group[1]) / len(group[1])
        ),
        ((region, list(records)) for region, records in groupby(sorted_data, key=lambda s: s['region']))
    ))


def average_order_value_per_region(sales_data: List[Dict]) -> List[Tuple[str, float]]:
    """
    Calculate average order value per region.
    
    Args:
        sales_data: List of sales records
        
    Returns:
        List of (region, avg_order_value) tuples
    """
    sorted_data = sorted(sales_data, key=lambda s: s['region'])
    
    return list(map(
        lambda group: (
            group[0],
            sum(s['total_order_value'] for s in group[1]) / len(group[1])
        ),
        ((region, list(records)) for region, records in groupby(sorted_data, key=lambda s: s['region']))
    ))


def order_counts_by_region(sales_data: List[Dict]) -> List[Tuple[str, int]]:
    """
    Count orders by region using groupby + len.
    
    Args:
        sales_data: List of sales records
        
    Returns:
        List of (region, order_count) tuples
    """
    sorted_data = sorted(sales_data, key=lambda s: s['region'])
    
    return list(map(
        lambda group: (group[0], len(group[1])),
        ((region, list(records)) for region, records in groupby(sorted_data, key=lambda s: s['region']))
    ))


def total_discount_per_region(sales_data: List[Dict]) -> List[Tuple[str, float]]:
    """
    Calculate total discount amount per region.
    
    Args:
        sales_data: List of sales records
        
    Returns:
        List of (region, total_discount) tuples
    """
    sorted_data = sorted(sales_data, key=lambda s: s['region'])
    
    return list(map(
        lambda group: (
            group[0],
            reduce(
                lambda acc, sale: acc + (sale['quantity'] * sale['unit_price'] * sale['discount']),
                group[1],
                0.0
            )
        ),
        groupby(sorted_data, key=lambda s: s['region'])
    ))


# ==================== PRODUCT ANALYSIS ====================

def revenue_by_product(sales_data: List[Dict]) -> List[Tuple[str, float]]:
    """
    Calculate total revenue by product.
    
    Args:
        sales_data: List of sales records
        
    Returns:
        List of (product, total_revenue) tuples
    """
    sorted_data = sorted(sales_data, key=lambda s: s['product'])
    
    return list(map(
        lambda group: (
            group[0],
            reduce(lambda acc, sale: acc + sale['total_order_value'], group[1], 0.0)
        ),
        groupby(sorted_data, key=lambda s: s['product'])
    ))


def units_sold_by_product(sales_data: List[Dict]) -> List[Tuple[str, int]]:
    """
    Calculate total units sold by product.
    
    Args:
        sales_data: List of sales records
        
    Returns:
        List of (product, total_units) tuples
    """
    sorted_data = sorted(sales_data, key=lambda s: s['product'])
    
    return list(map(
        lambda group: (
            group[0],
            reduce(lambda acc, sale: acc + sale['quantity'], group[1], 0)
        ),
        groupby(sorted_data, key=lambda s: s['product'])
    ))


def products_above_threshold(sales_data: List[Dict], threshold: float) -> List[str]:
    """
    Find high-performing products above revenue threshold using filter.
    
    Args:
        sales_data: List of sales records
        threshold: Minimum revenue threshold
        
    Returns:
        List of product names
    """
    product_revenues = revenue_by_product(sales_data)
    
    # Filter products above threshold
    high_performers = filter(lambda p: p[1] >= threshold, product_revenues)
    
    # Extract product names
    return list(map(lambda p: p[0], high_performers))


def top_n_products_by_revenue(sales_data: List[Dict], n: int) -> List[Tuple[str, float]]:
    """
    Get top N products by revenue using sorted + lambda.
    
    Args:
        sales_data: List of sales records
        n: Number of top products to return
        
    Returns:
        List of (product, revenue) tuples
    """
    product_revenues = revenue_by_product(sales_data)
    
    # Sort by revenue descending and take top N
    return sorted(product_revenues, key=lambda x: x[1], reverse=True)[:n]


# ==================== TEMPORAL ANALYSIS ====================

def total_sales_per_year(sales_data: List[Dict]) -> List[Tuple[int, float]]:
    """
    Calculate total sales per year.
    
    Args:
        sales_data: List of sales records
        
    Returns:
        List of (year, total_sales) tuples
    """
    # Extract year from date using lambda
    sales_with_year = map(
        lambda sale: {**sale, 'year': datetime.strptime(sale['date'], '%m/%d/%Y').year},
        sales_data
    )
    
    # Sort by year
    sorted_data = sorted(sales_with_year, key=lambda s: s['year'])
    
    # Group by year and sum
    return list(map(
        lambda group: (
            group[0],
            reduce(lambda acc, sale: acc + sale['total_order_value'], group[1], 0.0)
        ),
        groupby(sorted_data, key=lambda s: s['year'])
    ))


def total_sales_per_month_in_year(sales_data: List[Dict], year: int) -> List[Tuple[int, float]]:
    """
    Calculate total sales per month for a specific year.
    
    Args:
        sales_data: List of sales records
        year: Year to analyze
        
    Returns:
        List of (month, total_sales) tuples
    """
    # Filter sales for specific year
    year_sales = filter(
        lambda sale: datetime.strptime(sale['date'], '%m/%d/%Y').year == year,
        sales_data
    )
    
    # Add month to each sale
    sales_with_month = map(
        lambda sale: {**sale, 'month': datetime.strptime(sale['date'], '%m/%d/%Y').month},
        year_sales
    )
    
    # Sort by month
    sorted_data = sorted(sales_with_month, key=lambda s: s['month'])
    
    # Group by month and sum
    return list(map(
        lambda group: (
            group[0],
            reduce(lambda acc, sale: acc + sale['total_order_value'], group[1], 0.0)
        ),
        groupby(sorted_data, key=lambda s: s['month'])
    ))


# ==================== TOP PERFORMERS ====================

def highest_revenue_product(sales_data: List[Dict]) -> Tuple[str, float]:
    """
    Find product with highest revenue using reduce + max logic.
    
    Args:
        sales_data: List of sales records
        
    Returns:
        Tuple of (product_name, revenue)
    """
    product_revenues = revenue_by_product(sales_data)
    
    # Use reduce to find maximum
    return reduce(
        lambda max_prod, curr_prod: curr_prod if curr_prod[1] > max_prod[1] else max_prod,
        product_revenues
    )


def highest_revenue_region(sales_data: List[Dict]) -> Tuple[str, float]:
    """
    Find region with highest revenue.
    
    Args:
        sales_data: List of sales records
        
    Returns:
        Tuple of (region_name, revenue)
    """
    region_revenues = revenue_by_region(sales_data)
    
    return reduce(
        lambda max_region, curr_region: curr_region if curr_region[1] > max_region[1] else max_region,
        region_revenues
    )


# ==================== STATISTICS ====================

def comprehensive_revenue_stats(sales_data: List[Dict]) -> Dict[str, float]:
    """
    Calculate comprehensive revenue statistics using functional operations.
    
    Args:
        sales_data: List of sales records
        
    Returns:
        Dictionary with total, average, min, max revenue
    """
    # Stream of revenues using generator expression
    revenues = (sale['total_order_value'] for sale in sales_data)
    revenue_list = list(revenues)
    
    total = reduce(lambda acc, r: acc + r, revenue_list, 0.0)
    count = len(revenue_list)
    average = total / count if count > 0 else 0.0
    minimum = reduce(lambda a, b: a if a < b else b, revenue_list, revenue_list[0] if revenue_list else 0.0)
    maximum = reduce(lambda a, b: a if a > b else b, revenue_list, revenue_list[0] if revenue_list else 0.0)
    
    return {
        'total_revenue': total,
        'average_revenue': average,
        'min_revenue': minimum,
        'max_revenue': maximum,
        'order_count': count
    }


# ==================== CATEGORIZATION ====================

def products_by_discount_level(sales_data: List[Dict]) -> Dict[str, List[str]]:
    """
    Categorize products by discount level using filter + lambda.
    
    Levels:
    - No Discount: 0%
    - Low Discount: 0.01-0.10
    - Medium Discount: 0.11-0.25
    - High Discount: > 0.25
    
    Args:
        sales_data: List of sales records
        
    Returns:
        Dictionary with discount levels as keys, product lists as values
    """
    # Get unique products per discount level using functional approach
    no_discount = set(map(
        lambda s: s['product'],
        filter(lambda s: s['discount'] == 0, sales_data)
    ))
    
    low_discount = set(map(
        lambda s: s['product'],
        filter(lambda s: 0.01 <= s['discount'] <= 0.10, sales_data)
    ))
    
    medium_discount = set(map(
        lambda s: s['product'],
        filter(lambda s: 0.11 <= s['discount'] <= 0.25, sales_data)
    ))
    
    high_discount = set(map(
        lambda s: s['product'],
        filter(lambda s: s['discount'] > 0.25, sales_data)
    ))
    
    return {
        'No Discount': sorted(list(no_discount)),
        'Low Discount (1-10%)': sorted(list(low_discount)),
        'Medium Discount (11-25%)': sorted(list(medium_discount)),
        'High Discount (>25%)': sorted(list(high_discount))
    }
