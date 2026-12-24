# Customer Segmentation Using RFM Analysis and K-Means Clustering

## Project Overview

Customer segmentation is an important analytical technique that helps businesses understand their customers based on purchasing behaviour and develop targeted marketing strategies.

This project applies **RFM (Recency, Frequency, Monetary) analysis** and **K-Means clustering** to segment customers of an online retail business into distinct groups based on their purchasing patterns.

An interactive dashboard was developed using **Streamlit** to visualize customer segments, explore purchasing behaviour, compare cluster characteristics, and derive actionable business insights.

## Business Problem

An online retail company wants to understand its customer base and identify different types of customers based on their purchasing behaviour.

Treating all customers equally may result in ineffective marketing campaigns and missed opportunities to retain valuable customers.

The objective of this project is to:

- Identify high-value and loyal customers.
- Understand customer purchasing frequency and spending patterns.
- Identify inactive or potentially churned customers.
- Segment customers based on their purchasing behaviour.
- Provide data-driven recommendations for customer retention and targeted marketing.

## Dataset

**Dataset:** Online Retail Dataset

**Source:** UCI Machine Learning Repository / Online Retail Dataset.

The dataset contains transactional records of an online retail business.

### Dataset Attributes

| Feature | Description |
|---|---|
| InvoiceNo | Unique invoice number |
| StockCode | Product identification code |
| Description | Product description |
| Quantity | Number of products purchased |
| InvoiceDate | Date and time of transaction |
| UnitPrice | Price per unit |
| CustomerID | Unique customer identifier |
| Country | Customer's country |

The transaction-level dataset was transformed into a customer-level dataset using RFM feature engineering.

## Methodology

### 1. Data Cleaning and Preprocessing

- Identified and handled missing CustomerID values.
- Removed cancelled transactions.
- Removed invalid quantities and unit prices.
- Converted transaction dates into appropriate datetime format.
- Calculated transaction revenue using Quantity × UnitPrice.

### 2. Exploratory Data Analysis (EDA)

Conducted exploratory analysis to understand:

- Revenue distribution across countries.
- Top-performing products.
- Monthly sales trends.
- Customer purchasing patterns.
- Distribution of customer spending.

### 3. RFM Feature Engineering

Three behavioural features were calculated for every customer.

**Recency:** Number of days since the customer's most recent purchase.

**Frequency:** Number of unique invoices associated with the customer.

**Monetary:** Total amount spent by the customer.

These features provide a structured representation of individual customer purchasing behaviour.

### 4. Feature Scaling

Standardized the RFM variables using Scikit-learn's StandardScaler to ensure that differences in feature magnitudes do not disproportionately influence the clustering algorithm.

### 5. K-Means Clustering

Applied the K-Means unsupervised machine learning algorithm to group customers based on similarities in their RFM characteristics.

The optimal number of clusters was investigated using:

- Elbow Method (Within-Cluster Sum of Squares).
- Silhouette Score.

### 6. Customer Segment Interpretation

Analyzed the average RFM characteristics of each cluster and assigned meaningful customer segment labels.

The resulting customer segments include:

- Loyal Customers
- Recent - Promising Customers
- Churned Customers
- Other behaviour-based segments identified through cluster profiling.

*Segment definitions are based on the resulting cluster characteristics.*

### 7. Interactive Streamlit Dashboard

Developed an interactive dashboard to communicate the analytical results.

Dashboard features include:

- Overall customer analytics and KPI metrics.
- Customer distribution across segments.
- Recency, Frequency and Monetary distributions.
- Cluster-level purchasing behaviour comparison.
- Customer-level exploration and filtering.
- Business insights and marketing recommendations.
- Downloadable customer segmentation report.

## Dashboard Features

| Dashboard Section | Description |
|---|---|
| Overview | Total customers, total monetary value and average RFM metrics |
| Customer Segmentation | Customer distribution across different segments |
| RFM Analysis | Visual analysis of Recency, Frequency and Monetary |
| Cluster Performance | Comparison of average RFM characteristics |
| Customer Behaviour | Interactive scatter plots for purchasing patterns |
| Customer Explorer | Search and filter individual customers |
| Business Insights | Segment-level marketing recommendations |

## Technology Stack

| Category | Tools |
|---|---|
| Programming Language | Python |
| Data Manipulation | Pandas, NumPy |
| Exploratory Data Analysis | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Clustering Algorithm | K-Means |
| Dashboard Development | Streamlit |
| Interactive Visualization | Plotly |
| Development Environment | Jupyter Notebook, VS Code |

## Project Structure

```text
Customer-Segmentation-using-KMeans/
│
├── app.py
│
├── customer_segments.csv
│
├── customer_segmentation.ipynb
│
├── requirements.txt
│
└── README.md
```



## Requirements

```text
pandas
numpy
matplotlib
seaborn
scikit-learn
streamlit
plotly
openpyxl
```

## Business Applications and Recommendations

The customer segments can help businesses implement targeted marketing strategies.

| Customer Segment | Recommended Strategy |
|---|---|
| Loyal Customers | Loyalty rewards, VIP benefits and exclusive offers |
| Recent - Promising | Encourage repeat purchases through personalized promotions |
| Churned Customers | Re-engagement campaigns and targeted discounts |
| Other Segments | Develop segment-specific marketing strategies based on RFM characteristics |

## Key Learning Outcomes

Through this project, I gained practical experience in:

- Cleaning and preprocessing real-world transactional data.
- Performing exploratory data analysis.
- Feature engineering using RFM analysis.
- Applying unsupervised machine learning techniques.
- Evaluating clustering performance.
- Interpreting customer clusters from a business perspective.
- Developing interactive analytical dashboards using Streamlit.
- Translating statistical findings into actionable business recommendations.

## Future Enhancements

- Integrate customer lifetime value (CLV) estimation.
- Develop customer churn prediction models.
- Compare K-Means with Hierarchical Clustering and DBSCAN.
- Deploy the dashboard on Streamlit Community Cloud.
- Incorporate additional behavioural features for improved customer profiling.

## Author

**Mamilla Shiva Koteswara Rao**

M.Sc. Statistics | Data Analytics | Machine Learning

GitHub: [Github Profile](https://github.com/Mamilla-shiva)

---

*This project was developed as a practical application of statistical analysis, unsupervised machine learning, and interactive data visualization for retail customer analytics.*
