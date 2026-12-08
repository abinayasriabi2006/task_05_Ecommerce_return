E-COMMERCE RETURN INVESTIGATION REPORT

1. INTRODUCTION

E-commerce has become an important part of modern business. Customers can purchase different products through online platforms. However, product returns have become a major challenge for e-commerce companies.

Product returns may occur due to product quality issues, delayed delivery, incorrect product descriptions, customer dissatisfaction, or other reasons.

The main purpose of this project is to investigate product return patterns using data analysis techniques. This project uses Python libraries to analyse customer orders, product categories, prices, discounts, delivery times, and customer ratings.

The analysis helps identify patterns associated with product returns and provides useful information for business decision-making.

2. OBJECTIVES OF THE PROJECT

The main objectives are:

- To understand the e-commerce dataset.
- To perform statistical analysis on the available data.
- To identify product categories with high return rates.
- To investigate the relationship between product prices and returns.
- To analyse the impact of delivery time on product returns.
- To study the relationship between discounts and return rates.
- To investigate customer ratings and return behaviour.
- To identify unusual values using outlier detection methods.
- To perform hypothesis testing.
- To segment customers based on their purchasing and return behaviour.
- To provide business recommendations for reducing product returns.

3. DATASET DESCRIPTION

The dataset used in this project contains e-commerce order and return information.

The dataset includes important attributes such as:

- Category – Product category.
- Selling Price – Price of the purchased product.
- Actual Delivery Days – Number of days taken to deliver the product.
- Coupon Discount – Discount applied to the order.
- Review Rating – Customer rating for the product.
- Is Returned – Indicates whether the product was returned.

The dataset is analysed using Python to identify important patterns and relationships.

4. DATA UNDERSTANDING AND PREPROCESSING

The first step of the project is to understand the structure and quality of the dataset.

The following activities were performed:

4.1 Dataset Loading

The dataset was loaded using the Pandas library.

4.2 Dataset Structure

The number of rows, columns, and available attributes were examined.

4.3 Missing Value Analysis

Missing values were identified to understand whether any important information was unavailable.

4.4 Duplicate Value Analysis

Duplicate records were checked to understand the quality of the dataset.

4.5 Data Type Analysis

The data types of different columns were examined to ensure that the values were suitable for analysis.

5. STATISTICAL ANALYSIS

Statistical analysis was performed to understand the numerical characteristics of the dataset.

The following statistical measures were used:

Mean: Calculates the average value of numerical data.

Median: Identifies the middle value of the dataset.

Standard Deviation: Measures how much the values differ from the average.

Quartiles: Divide the data into four equal parts.

These statistical measures help understand the distribution and variation of the dataset.

6. RETURN PATTERN INVESTIGATION

This section investigates different factors associated with product returns.

6.1 Category vs Return Rate

Product categories were analysed to identify categories with higher return rates.

The category-wise return rate helps businesses understand which product categories require more attention.

![alt text](<../images/Return Status 2.png>)

6.2 Price vs Return Rate

Product prices were divided into different price ranges to investigate return behaviour.

This analysis helps identify whether return rates vary across different product price ranges.

![alt text](<../images/Return Status 3.png>)

6.3 Delivery Time vs Return Rate

Delivery days were analysed to understand whether delivery time is associated with product returns.

The return rate was calculated for different delivery time ranges.

![alt text](<../images/Return Status 4.png>)

6.4 Discounts vs Return Rate

Discount ranges were compared with return rates to investigate customer return behaviour for discounted purchases.

This analysis helps businesses understand whether different discount levels are associated with different return rates.

![alt text](<../images/Discount Range.png>)

6.5 Customer Rating vs Return Rate

Customer ratings were analysed to understand the relationship between customer satisfaction and product returns.

The return rate was calculated for different rating values.

![alt text](<../images/Customer Rating.png>)

7. OUTLIER ANALYSIS

Outlier analysis was performed to identify unusual values in the dataset.

The following areas were investigated:

7.1 Customers with Very High Return Frequency

Customer return frequency was examined to identify customers with unusually high numbers of returns.

7.2 Extremely Delayed Deliveries

Delivery time values were analysed to identify unusually delayed orders.

7.3 High-Priced Items with High Returns

Returned products with unusually high selling prices were investigated.

7.4 Outlier Detection Methods

The following methods were used:

- Box Plot
- Interquartile Range (IQR)
- Z-Score

These methods help identify unusual observations that may require further investigation.


8. HYPOTHESIS TESTING

Hypothesis testing was performed to examine whether delivery time differs significantly between returned and non-returned products.

Null Hypothesis (H0):

There is no statistically significant difference in average delivery time between returned and non-returned products.

Alternative Hypothesis (H1):

There is a statistically significant difference in average delivery time between returned and non-returned products.

An independent two-sample T-Test was performed.

P-Value:  2.0660687958696292e-147

Result:

If the P-value is less than 0.05, the null hypothesis is rejected. Otherwise, there is insufficient evidence to reject the null hypothesis.

This test helps determine whether the observed difference in delivery times is statistically significant.

9. CUSTOMER SEGMENTATION

Customer segmentation was performed to understand different customer behaviour patterns.

Customers were divided into five groups.

9.1 High-Return Customers

These customers have comparatively high return rates. Their return behaviour should be monitored to identify repeated return patterns.

9.2 Discount-Driven Customers

These customers have higher average discount usage. Their purchasing and return patterns can help businesses review discount strategies.

9.3 Premium Customers

These customers purchase products with comparatively higher prices. Product quality and customer experience are important areas to monitor.

9.4 Delayed Delivery Customers

These customers experience comparatively longer delivery times. Delivery performance should be monitored to improve their experience.

9.5 Low-Rating Customers

These customers provide comparatively lower product ratings. Their feedback can help identify product and service issues.

10. BUSINESS INSIGHTS

The analysis provides useful insights into e-commerce return behaviour.

The important areas investigated include:

- Factors associated with product returns.
- Product categories with higher return rates.
- Relationship between delivery time and returns.
- Relationship between discounts and returns.
- Customer groups requiring intervention.
- Unusual return and delivery patterns.

These insights help businesses understand areas that require improvement.

11. CONCLUSION

The E-Commerce Return Rate Investigation project focuses on analysing product returns using statistical and data analysis techniques.

Different factors such as product category, selling price, delivery time, discounts, and customer ratings were investigated.

Outlier analysis, hypothesis testing, and customer segmentation were also performed to understand return patterns.

The results of this investigation can help e-commerce businesses identify areas that need attention, improve operational performance, understand customer behaviour, and develop suitable strategies to reduce product returns.

Overall, this project demonstrates how data analysis can support better decision-making in e-commerce businesses.