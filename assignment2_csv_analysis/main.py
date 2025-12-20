"""
Main orchestration module for CSV Analysis assignment.

This module demonstrates:
- Functional programming paradigms
- Stream operations with generators
- Data aggregation with groupby
- Lambda expressions throughout
"""

from data_loader import load_sales_data, get_validation_errors
from queries import (
    # Regional
    revenue_by_region,
    average_unit_price_per_region,
    average_order_value_per_region,
    order_counts_by_region,
    total_discount_per_region,
    # Product
    revenue_by_product,
    units_sold_by_product,
    products_above_threshold,
    top_n_products_by_revenue,
    # Temporal
    total_sales_per_year,
    total_sales_per_month_in_year,
    # Top Performers
    highest_revenue_product,
    highest_revenue_region,
    # Statistics
    comprehensive_revenue_stats,
    # Categorization
    products_by_discount_level
)
from config import DATA_FILE, TOP_N_PRODUCTS, HIGH_VALUE_THRESHOLD, ANALYSIS_YEAR


def print_section(title: str):
    """Helper function to print section headers."""
    print(f"\n{'='*80}")
    print(f"  {title}")
    print(f"{'='*80}\n")


def main():
    """
    Main execution function demonstrating all analysis queries.
    All operations use functional programming principles.
    """
    print("="*80)
    print("CSV SALES DATA ANALYSIS - Functional Programming Approach")
    print("="*80)
    
    try:
        # Data Validation Check
        print("\nChecking data validation...")
        errors = get_validation_errors(DATA_FILE)
        if errors:
            print(f"Found {len(errors)} validation errors:")
            for row_num, error in errors[:5]:
                print(f"  Row {row_num}: {error}")
        else:
            print("✓ All data passed validation")
        
        # Load Data
        print(f"\nLoading data from {DATA_FILE}...")
        sales_data = load_sales_data(DATA_FILE)
        print(f"✓ Loaded {len(sales_data)} valid sales records")
        
        if not sales_data:
            print("\n⚠ WARNING: No valid sales data found. Exiting.")
            return
        
        # ==================== REGIONAL ANALYSIS ====================
        print_section("REGIONAL ANALYSIS")
        
        print("1. Revenue by Region:")
        for region, revenue in sorted(revenue_by_region(sales_data), key=lambda x: x[1], reverse=True):
            print(f"   {region:15s} ${revenue:,.2f}")
        
        print("\n2. Average Unit Price Per Region:")
        for region, avg_price in sorted(average_unit_price_per_region(sales_data), key=lambda x: x[0]):
            print(f"   {region:15s} ${avg_price:,.2f}")
        
        print("\n3. Average Order Value Per Region:")
        for region, avg_order in sorted(average_order_value_per_region(sales_data), key=lambda x: x[1], reverse=True):
            print(f"   {region:15s} ${avg_order:,.2f}")
        
        print("\n4. Order Counts by Region:")
        for region, count in sorted(order_counts_by_region(sales_data), key=lambda x: x[1], reverse=True):
            print(f"   {region:15s} {count:,} orders")
        
        print("\n5. Total Discount Per Region:")
        for region, discount in sorted(total_discount_per_region(sales_data), key=lambda x: x[1], reverse=True):
            print(f"   {region:15s} ${discount:,.2f}")
        
        # ==================== PRODUCT ANALYSIS ====================
        print_section("PRODUCT ANALYSIS")
        
        print("1. Top Revenue Products:")
        for product, revenue in revenue_by_product(sales_data)[:5]:
            print(f"   {product:30s} ${revenue:,.2f}")
        
        print("\n2. Top Units Sold:")
        for product, units in sorted(units_sold_by_product(sales_data), key=lambda x: x[1], reverse=True)[:5]:
            print(f"   {product:30s} {units:,} units")
        
        print(f"\n3. High-Performing Products (Revenue > ${HIGH_VALUE_THRESHOLD:,.2f}):")
        high_performers = products_above_threshold(sales_data, HIGH_VALUE_THRESHOLD)
        for product in high_performers[:10]:
            print(f"   • {product}")
        print(f"   Total: {len(high_performers)} products")
        
        print(f"\n4. Top {TOP_N_PRODUCTS} Products by Revenue:")
        for idx, (product, revenue) in enumerate(top_n_products_by_revenue(sales_data, TOP_N_PRODUCTS), 1):
            print(f"   {idx}. {product:30s} ${revenue:,.2f}")
        
        # ==================== TEMPORAL ANALYSIS ====================
        print_section("TEMPORAL ANALYSIS")
        
        print("1. Total Sales Per Year:")
        for year, sales in total_sales_per_year(sales_data):
            print(f"   {year}: ${sales:,.2f}")
        
        print(f"\n2. Monthly Sales for {ANALYSIS_YEAR}:")
        month_names = ["", "Jan", "Feb", "Mar", "Apr", "May", "Jun", 
                       "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
        for month, sales in total_sales_per_month_in_year(sales_data, ANALYSIS_YEAR):
            print(f"   {month_names[month]:3s} {ANALYSIS_YEAR}: ${sales:,.2f}")
        
        # ==================== TOP PERFORMERS ====================
        print_section("TOP PERFORMERS")
        
        product, revenue = highest_revenue_product(sales_data)
        print(f"1. Highest Revenue Product:")
        print(f"   {product} - ${revenue:,.2f}")
        
        region, revenue = highest_revenue_region(sales_data)
        print(f"\n2. Highest Revenue Region:")
        print(f"   {region} - ${revenue:,.2f}")
        
        # ==================== STATISTICS ====================
        print_section("COMPREHENSIVE REVENUE STATISTICS")
        
        stats = comprehensive_revenue_stats(sales_data)
        print(f"Total Revenue:   ${stats['total_revenue']:,.2f}")
        print(f"Average Revenue: ${stats['average_revenue']:,.2f}")
        print(f"Minimum Revenue: ${stats['min_revenue']:,.2f}")
        print(f"Maximum Revenue: ${stats['max_revenue']:,.2f}")
        print(f"Order Count:     {stats['order_count']:,}")
        
        # ==================== CATEGORIZATION ====================
        print_section("PRODUCTS BY DISCOUNT LEVEL")
        
        discount_categories = products_by_discount_level(sales_data)
        for category, products in discount_categories.items():
            print(f"{category}:")
            if products:
                for product in products[:5]:
                    print(f"   • {product}")
                if len(products) > 5:
                    print(f"   ... and {len(products) - 5} more")
            else:
                print("   (none)")
            print()
        
        print("="*80)
        print("Analysis Complete!")
        print("="*80)
        
    except FileNotFoundError:
        print(f"\n✗ ERROR: Data file not found - {DATA_FILE}")
    except Exception as e:
        print(f"\n✗ ERROR: {str(e)}")
    finally:
        print("\nThank you for using the CSV Sales Analysis tool!")


if __name__ == "__main__":
    main()
