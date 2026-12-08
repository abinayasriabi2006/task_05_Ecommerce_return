import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import ttest_ind
print("Libraries imported successfully!")

data = pd.read_csv("data/india_ecommerce_orders_returns.csv")
print(data.head())

print("\nDataset Shape:")
print(data.shape)
print("\nColumn Names:")
print(data.columns.tolist())
print("\nDataset Information:")
data.info()
print("\nMissing Values:")
print(data.isnull().sum())
print("\nDuplicate Rows:")
print(data.duplicated().sum())

total_orders=data['order_id'].nunique()
total_returns = data['is_returned'].sum()
return_percentage = (total_returns/len(data))*100
print("\n--- Return Analysis---")
print("Total Orders:",total_orders)
print("Total Returned Prodects:",total_returns)
print("Return Percentage:",round(return_percentage,2),"%")

# Phase 2: Descriptive Statistical Analysis

# Select numeric columns only
numeric_data = data.select_dtypes(include='number')

print("\n--- Statistical Analysis ---")

print("\nMean:")
print(numeric_data.mean())

print("\nMedian:")
print(numeric_data.median())

print("\nStandard Deviation:")
print(numeric_data.std())

print("\nQuartiles:")
print(numeric_data.quantile([0.25, 0.50, 0.75]))

print("\nDistribution Analysis:")
print(numeric_data.describe())

print("\nDataset Columns:")
print(data.columns.tolist())

# Category vs Return Rate

category_return = data.groupby('category')['is_returned'].mean() * 100

print("\nCategory vs Return Rate:")
print(category_return)

plt.figure(figsize=(10,5))

sns.barplot(x=category_return.index, y=category_return.values)

plt.title("Category vs Return Rate")
plt.xlabel("Product Category")
plt.ylabel("Return Rate (%)")

plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

print("\nCategory vs Return Rate:")

category_return = data.groupby('category')['is_returned'].mean() * 100

print(category_return)

category_return.plot(kind='bar', figsize=(10,5))

plt.title("Category vs Return Rate")
plt.xlabel("Category")
plt.ylabel("Return Rate (%)")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

print("\nDescriptive Analysis Questions:")

# Average Delivery Duration
print("Average Delivery Duration:",
      data['actual_delivery_days'].mean())

# Average Product Price
print("Average Product Price:",
      data['selling_price'].mean())

# Average Customer Rating
print("Average Customer Rating:",
      data['review_rating'].mean())

# Price vs Return Rate

price_data = data[['selling_price', 'is_returned']].dropna()

price_data['price_range'] = pd.qcut(
    price_data['selling_price'],
    q=5,
    duplicates='drop'
)

price_return_rate = price_data.groupby(
    'price_range',
    observed=False
)['is_returned'].mean() * 100

print("\nPrice vs Return Rate:")
print(price_return_rate)

plt.figure(figsize=(10, 5))
price_return_rate.plot(kind='bar')

plt.title("Price vs Return Rate")
plt.xlabel("Product Price")
plt.ylabel("Return Rate (%)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Delivery Time vs Return Rate

delivery_data = data[['actual_delivery_days', 'is_returned']].dropna()

delivery_data['delivery_range'] = pd.qcut(
    delivery_data['actual_delivery_days'],
    q=5,
    duplicates='drop'
)

delivery_return = delivery_data.groupby(
    'delivery_range',
    observed=False
)['is_returned'].mean() * 100

print("Delivery Time vs Return Rate:")
print(delivery_return)

delivery_return.plot(kind='bar', figsize=(10, 5))

plt.title("Delivery Time vs Return Rate")
plt.xlabel("Delivery Days")
plt.ylabel("Return Rate (%)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Discounts vs Return Rate

discount_data = data[['coupon_discount', 'is_returned']].dropna()

discount_data['discount_range'] = pd.qcut(
    discount_data['coupon_discount'],
    q=5,
    duplicates='drop'
)

discount_return = discount_data.groupby(
    'discount_range',
    observed=False
)['is_returned'].mean() * 100

print("Discounts vs Return Rate:")
print(discount_return)

discount_return.plot(kind='bar', figsize=(10, 5))

plt.title("Discounts vs Return Rate")
plt.xlabel("Discount Range")
plt.ylabel("Return Rate (%)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Discounts vs Return Rate

discount_data = data[['coupon_discount', 'is_returned']].dropna()

discount_data['discount_range'] = pd.qcut(
    discount_data['coupon_discount'],
    q=5,
    duplicates='drop'
)

discount_return = discount_data.groupby(
    'discount_range',
    observed=False
)['is_returned'].mean() * 100

print("Discounts vs Return Rate:")
print(discount_return)

discount_return.plot(kind='bar', figsize=(10, 5))

plt.title("Discounts vs Return Rate")
plt.xlabel("Discount Range")
plt.ylabel("Return Rate (%)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Customer Rating vs Return Rate

rating_data = data[['review_rating', 'is_returned']].dropna()

rating_return = rating_data.groupby(
    'review_rating'
)['is_returned'].mean() * 100

print("Customer Rating vs Return Rate:")
print(rating_return)

rating_return.plot(kind='bar', figsize=(10, 5))

plt.title("Customer Rating vs Return Rate")
plt.xlabel("Customer Rating")
plt.ylabel("Return Rate (%)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# Boxplots

columns = [
    'selling_price',
    'actual_delivery_days',
    'coupon_discount',
    'review_rating'
]

for col in columns:
    plt.figure(figsize=(8, 5))

    sns.boxplot(data=data, x='is_returned', y=col)

    plt.title(col + " vs Return Status")
    plt.xlabel("Return Status")
    plt.ylabel(col)

    plt.show()

    # PHASE 4 - OUTLIER ANALYSIS

# 1. Customer with Very High Return Frequency

customer_columns = [
    'customer_id', 'customerid', 'Customer_ID', 'customerId'
]

customer_col = next(
    (col for col in customer_columns if col in data.columns),
    None
)

if customer_col:
    customer_returns = data[data['is_returned'] == 1].groupby(
        customer_col
    ).size().sort_values(ascending=False)

    print("\nCustomers with Very High Return Frequency:")
    print(customer_returns.head(10))

    customer_returns.head(10).plot(
        kind='bar', figsize=(10, 5)
    )

    plt.title("Top 10 Customers with Highest Returns")
    plt.xlabel("Customer ID")
    plt.ylabel("Number of Returns")
    plt.tight_layout()
    plt.show()

else:
    print("Customer ID column not found. Check data.columns")


# 2. Extremely Delayed Deliveries

delivery = data['actual_delivery_days'].dropna()

Q1 = delivery.quantile(0.25)
Q3 = delivery.quantile(0.75)
IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

delayed_outliers = delivery[
    (delivery < lower_limit) | (delivery > upper_limit)
]

print("\nExtremely Delayed Deliveries:")
print(delayed_outliers)

print("Number of Delayed Delivery Outliers:",
      len(delayed_outliers))

plt.figure(figsize=(8, 5))
sns.boxplot(x=delivery)

plt.title("Delivery Time Outlier Analysis")
plt.xlabel("Delivery Days")
plt.show()


# 3. High-Priced Items with High Returns

returned_prices = data[
    data['is_returned'] == 1
]['selling_price'].dropna()

Q1_price = returned_prices.quantile(0.25)
Q3_price = returned_prices.quantile(0.75)
IQR_price = Q3_price - Q1_price

price_limit = Q3_price + 1.5 * IQR_price

high_price_returns = returned_prices[
    returned_prices > price_limit
]

print("\nHigh-Priced Items with High Returns:")
print(high_price_returns)

print("Number of High-Priced Returned Items:",
      len(high_price_returns))

plt.figure(figsize=(8, 5))
sns.boxplot(x=returned_prices)

plt.title("High-Priced Returned Items")
plt.xlabel("Selling Price")
plt.show()


# 4. Z-Score Analysis

delivery_mean = delivery.mean()
delivery_std = delivery.std()

if delivery_std != 0:
    delivery_zscore = (
        delivery - delivery_mean
    ) / delivery_std

    zscore_outliers = delivery[
        delivery_zscore.abs() > 3
    ]

    print("\nZ-Score Outliers in Delivery:")
    print(zscore_outliers)

    print("Number of Z-Score Outliers:",
          len(zscore_outliers))

# PHASE 5 - HYPOTHESIS TESTING

# Separate delivery days based on return status

returned = data[
    data['is_returned'] == 1
]['actual_delivery_days'].dropna()

not_returned = data[
    data['is_returned'] == 0
]['actual_delivery_days'].dropna()


# Calculate average delivery days

print("Average Delivery Days of Returned Products:",
      returned.mean())

print("Average Delivery Days of Not Returned Products:",
      not_returned.mean())


# Perform T-Test

t_statistic, p_value = ttest_ind(
    returned,
    not_returned,
    equal_var=False
)

print("\nT-Test Results")
print("T-Statistic:", t_statistic)
print("P-Value:", p_value)


# Hypothesis Decision

if p_value < 0.05:
    print("\nReject Null Hypothesis (H0)")
    print("Delivery time significantly impacts return behavior.")
else:
    print("\nAccept Null Hypothesis (H0)")
    print("No significant impact of delivery time on return behavior.")

# PHASE 6 - CUSTOMER SEGMENTATION

# Find Customer ID column

customer_columns = [
    'customer_id', 'customerid', 'Customer_ID', 'customerId'
]

customer_col = next(
    (col for col in customer_columns if col in data.columns),
    None
)

if customer_col is None:
    print("Customer ID column not found.")
    print("Available columns:", data.columns.tolist())

else:
    # Convert required columns into numeric values

    segment_data = data.copy()

    numeric_columns = [
        'is_returned',
        'coupon_discount',
        'selling_price',
        'actual_delivery_days',
        'review_rating'
    ]

    for col in numeric_columns:
        segment_data[col] = pd.to_numeric(
            segment_data[col], errors='coerce'
        )

    # Calculate customer-level behavior

    customer_summary = segment_data.groupby(customer_col).agg(
        return_rate=('is_returned', 'mean'),
        avg_discount=('coupon_discount', 'mean'),
        avg_price=('selling_price', 'mean'),
        avg_delivery_days=('actual_delivery_days', 'mean'),
        avg_rating=('review_rating', 'mean'),
        total_orders=('is_returned', 'count')
    )

    # 1. High-Return Customers

    high_return_limit = customer_summary['return_rate'].quantile(0.75)

    high_return = customer_summary[
        customer_summary['return_rate'] >= high_return_limit
    ]

    # 2. Discount-Driven Customers

    discount_limit = customer_summary['avg_discount'].quantile(0.75)

    discount_driven = customer_summary[
        customer_summary['avg_discount'] >= discount_limit
    ]

    # 3. Premium Customers

    premium_limit = customer_summary['avg_price'].quantile(0.75)

    premium = customer_summary[
        customer_summary['avg_price'] >= premium_limit
    ]

    # 4. Delayed Delivery Customers

    delivery_limit = customer_summary['avg_delivery_days'].quantile(0.75)

    delayed_delivery = customer_summary[
        customer_summary['avg_delivery_days'] >= delivery_limit
    ]

    # 5. Low-Rating Customers

    rating_limit = customer_summary['avg_rating'].quantile(0.25)

    low_rating = customer_summary[
        customer_summary['avg_rating'] <= rating_limit
    ]

    # Display Customer Groups

    print("\n1. High-Return Customers")
    print(high_return)

    print("\n2. Discount-Driven Customers")
    print(discount_driven)

    print("\n3. Premium Customers")
    print(premium)

    print("\n4. Delayed Delivery Customers")
    print(delayed_delivery)

    print("\n5. Low-Rating Customers")
    print(low_rating)

    # Analyze Behavior Differences

    groups = {
        'High-Return Customers': high_return,
        'Discount-Driven Customers': discount_driven,
        'Premium Customers': premium,
        'Delayed Delivery Customers': delayed_delivery,
        'Low-Rating Customers': low_rating
    }

    print("\nCUSTOMER BEHAVIOR DIFFERENCES")

    for group_name, group_data in groups.items():
        print("\n", group_name)
        print("Number of Customers:", len(group_data))
        print("Average Return Rate:",
              group_data['return_rate'].mean() * 100)
        print("Average Discount:",
              group_data['avg_discount'].mean())
        print("Average Product Price:",
              group_data['avg_price'].mean())
        print("Average Delivery Days:",
              group_data['avg_delivery_days'].mean())
        print("Average Customer Rating:",
              group_data['avg_rating'].mean())

# PHASE 7 - BUSINESS INSIGHTS

print("\n========== BUSINESS INSIGHTS ==========")


# 1. Which factors contribute most to returns?

print("\n1. FACTORS CONTRIBUTING TO RETURNS")

factors = [
    'selling_price',
    'actual_delivery_days',
    'coupon_discount',
    'review_rating'
]

for col in factors:
    correlation = data[col].corr(data['is_returned'])
    print(col, ":", correlation)


# 2. Which categories are risky?

print("\n2. RISKY CATEGORIES")

category_returns = (
    data.groupby('category')['is_returned'].mean() * 100
)

print(category_returns.sort_values(ascending=False))


# 3. Does delayed delivery increase return probability?

print("\n3. DELIVERY DELAY AND RETURN PROBABILITY")

delivery_groups = data[['actual_delivery_days', 'is_returned']].dropna()

delivery_groups['delivery_group'] = pd.qcut(
    delivery_groups['actual_delivery_days'],
    q=5,
    duplicates='drop'
)

delivery_result = (
    delivery_groups.groupby(
        'delivery_group',
        observed=False
    )['is_returned'].mean() * 100
)

print(delivery_result)


# 4. Which customer groups need intervention?

print("\n4. CUSTOMER GROUPS NEEDING INTERVENTION")

print("High-Return Customers:", len(high_return))
print("Discount-Driven Customers:", len(discount_driven))
print("Premium Customers:", len(premium))
print("Delayed Delivery Customers:", len(delayed_delivery))
print("Low-Rating Customers:", len(low_rating))

