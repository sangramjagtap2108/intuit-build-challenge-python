# Assignment 2: CSV Sales Data Analysis

## Overview
This assignment demonstrates proficiency with **functional programming** by performing various aggregation and grouping operations on sales data in CSV format. The implementation showcases:

- **Functional Programming**: Pure functions, immutability, higher-order functions
- **Stream Operations**: Lazy evaluation with generators, pipeline processing
- **Data Aggregation**: Grouping and aggregation using `itertools.groupby()` and `reduce()`
- **Lambda Expressions**: Extensive use of lambdas throughout the codebase

## Project Structure

```
assignment2_csv_analysis/
├── data/
│   └── sales_data.csv          # Sales dataset (1000+ records)
├── data_loader.py              # CSV loading with validation
├── queries.py                  # All analysis functions
├── main.py                     # Orchestration and display
├── config.py                   # Configuration constants
├── tests/
│   ├── test_data_loader.py     # Data loader tests
│   └── test_queries.py         # Query function tests
├── PROGRAM_OUTPUT.txt          # Sample program execution output
├── TEST_CASE_OUTPUT.txt        # Sample test execution output
└── README.md                   # This file
```

## Quick Start

### Prerequisites
- **Python**: 3.7 or higher
- **Git**: For cloning the repository
- **No external dependencies** (uses only built-in modules)

### Installation & Execution

**Clone the Repository**

```bash
git clone https://github.com/yourusername/intuit-build-challenge-python.git
cd intuit-build-challenge-python/assignment2_csv_analysis
```

**Run the Application**

```bash
python main.py
```

**Expected Output:**

```
================================================================================
CSV SALES DATA ANALYSIS - Functional Programming Approach
================================================================================

Checking data validation...
✓ All data passed validation

Loading data from data/sales_data.csv...
✓ Loaded 1000 valid sales records

================================================================================
  REGIONAL ANALYSIS
================================================================================

1. Revenue by Region:
   East            $1,807,157.82
   West            $1,741,516.46
   ...
================================================================================
Analysis Complete!
================================================================================
```

**Run All Tests**

```bash
python -m unittest discover tests -v
```

**Expected Result:**

```
================================================================================
   DATA VALIDATION TESTS
================================================================================
...
✓ PASSED: All tests completed

Total Records Tested: 1,000
Tests run: 23, Failures: 0, Errors: 0
```

**Run Individual Test Files**

```bash
# Data validation tests only
python -m unittest tests.test_data_loader -v

# Analysis function tests only
python -m unittest tests.test_queries -v
```

## Dataset Description

### CSV Structure
The sales dataset contains the following columns:

| Column | Type | Description |
|--------|------|-------------|
| OrderID | String | Unique order identifier |
| Date | String | Order date (MM/DD/YYYY) |
| Region | String | Geographic region (East, West, North, South) |
| Product | String | Product name |
| Quantity | Integer | Number of units sold |
| UnitPrice | Float | Price per unit |
| Discount | Float | Discount rate (0.0 - 1.0) |
| TotalOrderValue | Float | Total order amount |

### Data Validation Rules
All data is validated against these rules:

- **OrderID**: Non-null, non-empty
- **Date**: Must match MM/DD/YYYY format
- **Region**: Non-null, non-empty
- **Product**: Non-null, non-empty
- **Quantity**: Must be positive (> 0)
- **UnitPrice**: Must be non-negative (≥ 0)
- **Discount**: Must be non-negative (≥ 0)
- **TotalOrderValue**: Must be non-negative (≥ 0)

## Analysis Methods

### Regional Analysis
1. **Revenue by Region** - Total revenue per geographic region
2. **Average Unit Price Per Region** - Average product price by region
3. **Average Order Value Per Region** - Average order size by region
4. **Order Counts by Region** - Number of orders per region
5. **Total Discount Per Region** - Total discount amount by region

### Product Analysis
1. **Revenue by Product** - Total revenue per product
2. **Units Sold by Product** - Total quantity sold per product
3. **Products Above Threshold** - High-performing products exceeding revenue threshold
4. **Top N Products by Revenue** - Ranked list of top revenue generators

### Temporal Analysis
1. **Total Sales Per Year** - Annual sales aggregation
2. **Total Sales Per Month in Year** - Monthly breakdown for specific year

### Top Performers
1. **Highest Revenue Product** - Single best-performing product
2. **Highest Revenue Region** - Top revenue-generating region

### Statistics
1. **Comprehensive Revenue Stats** - Total, average, min, max revenue and order count

### Categorization
1. **Products by Discount Level** - Categorize products into discount tiers:
   - No Discount (0%)
   - Low Discount (1-10%)
   - Medium Discount (11-25%)
   - High Discount (>25%)

## Functional Programming Techniques

### 1. Pure Functions
All analysis functions are pure - no side effects, same input always produces same output:

```python
def revenue_by_region(sales_data: List[Dict]) -> List[Tuple[str, float]]:
    """Pure function: No side effects, deterministic"""
    sorted_data = sorted(sales_data, key=lambda s: s['region'])
    return list(map(...))
```

### 2. map() and filter()
Extensive use of `map()` for transformations and `filter()` for selection:

```python
# Filter high-value orders
high_value = list(filter(lambda s: s['revenue'] > 1000, sales_data))

# Transform to revenue stream
revenues = map(lambda s: s['total_order_value'], sales_data)
```

### 3. reduce() for Aggregations
Using `functools.reduce()` for aggregation operations:

```python
from functools import reduce

total = reduce(lambda acc, sale: acc + sale['revenue'], sales_data, 0.0)
```

### 4. itertools.groupby()
Grouping operations using `itertools.groupby()`:

```python
from itertools import groupby

sorted_data = sorted(sales_data, key=lambda s: s['category'])
grouped = groupby(sorted_data, key=lambda s: s['category'])
```

### 5. Lambda Expressions
Lambdas used throughout for concise anonymous functions:

```python
sorted(data, key=lambda x: x['revenue'], reverse=True)
filter(lambda s: s['region'] == 'North', sales_data)
map(lambda s: s['quantity'] * s['unit_price'], sales_data)
```

### 6. Generator Expressions
Lazy evaluation with generator expressions for memory efficiency:

```python
# Stream of revenues (lazy evaluation)
revenues = (sale['total_order_value'] for sale in sales_data)
total = sum(revenues)  # Computed on demand
```

## Design Decisions and Assumptions

### 1. Pure Functional Approach
**Decision**: Use only built-in Python functional tools (no pandas)  
**Rationale**: Clearly demonstrates functional programming concepts without hiding behind high-level libraries

### 2. CSV Module for Loading
**Decision**: Use `csv.DictReader` instead of pandas  
**Rationale**: Lightweight, no external dependencies, allows explicit functional transformations

### 3. Data Validation
**Decision**: Implement comprehensive validation rules  
**Rationale**: Ensures data quality and demonstrates error handling in functional style

### 4. groupby() Requirement
**Assumption**: Data must be sorted before using `itertools.groupby()`  
**Implementation**: All grouping operations include pre-sorting step

### 5. Date Format
**Assumption**: All dates are in MM/DD/YYYY format  
**Rationale**: Consistent with provided dataset format

### 6. Discount Representation
**Assumption**: Discounts are represented as decimals (0.10 = 10%)  
**Rationale**: Standard financial representation in the dataset

## Code Quality

### Clean Code Principles
- **Modular Design**: Separate modules for loading, queries, and orchestration
- **Pure Functions**: No side effects, testable in isolation
- **Type Hints**: All functions include type annotations
- **Docstrings**: Comprehensive documentation for all functions
- **Descriptive Names**: Clear, meaningful variable and function names

### Testing
- **Unit Tests**: Comprehensive test coverage for data loader and queries
- **Edge Cases**: Tests include empty data, invalid data, boundary conditions
- **Pure Function Testing**: Functions are easily testable due to no side effects

## Performance Considerations

1. **Lazy Evaluation**: Generator expressions avoid loading entire datasets into memory
2. **Single Pass**: Many operations use generators for single-pass processing
3. **Efficient Sorting**: Pre-sort data once for multiple groupby operations
4. **Immutability**: No in-place modifications, all transformations create new structures

## Key Learning Outcomes

1. ✅ Mastery of Python's functional programming tools
2. ✅ Understanding of stream/pipeline processing
3. ✅ Proficiency with data aggregation patterns
4. ✅ Effective use of lambda expressions
5. ✅ Clean, modular code architecture
6. ✅ Comprehensive data validation
7. ✅ Pure functional programming principles

---

**Assignment**: Intuit Build Challenge - Assignment 2  
**Date**: December 2025
