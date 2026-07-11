# Customer Churn EDA

## Overview

In this project, I performed Exploratory Data Analysis (EDA) on a customer churn dataset to understand customer behavior and identify patterns that may explain why customers leave the bank.

The goal was to explore the data, visualize important trends, and turn the findings into meaningful business insights before building any machine learning model.

---

## Dataset

The dataset contains information about bank customers, including:

- Credit Score
- Country
- Gender
- Age
- Tenure
- Balance
- Number of Products
- Credit Card Status
- Active Member Status
- Estimated Salary
- Churn Status

---

## Tools Used

- Python
- Pandas
- Matplotlib
- Seaborn

---

## Project Structure

```
Customer-Churn-EDA/
│
├── data/
├── output/
│   ├── charts/
│   └── eda_summary.txt
├── src/
│   └── eda.py
├── README.md
└── requirements.txt
```

---

## Visualizations

### Customer Churn Distribution

![Customer Churn](output/charts/customer_churn_distribution.png)

Most customers stayed with the bank, while a smaller group left.

---

### Customer Distribution by Country

![Country Distribution](output/charts/country_distribution.png)

France has the largest customer base in the dataset.

---

### Age Distribution

![Age Distribution](output/charts/age_distribution.png)

Most customers are between 30 and 45 years old.

---

### Customer Churn by Country

![Churn by Country](output/charts/churn_by_country.png)

Germany shows comparatively higher customer churn than the other countries.

---

### Customer Churn by Gender

![Churn by Gender](output/charts/churn_by_gender.png)

Female customers appear to churn more frequently than male customers.

---

### Correlation Heatmap

![Correlation Heatmap](output/charts/correlation_heatmap.png)

Age shows the strongest positive relationship with churn, while active members are less likely to churn.

---

## Key Insights

- France has the highest number of customers.
- Most customers are between 30 and 45 years old.
- Most credit scores fall between 600 and 700.
- Germany has comparatively higher customer churn.
- Female customers churn more often than male customers.
- Active members are less likely to leave the bank.
- Customers with one product churn more than customers with two products.
- No feature has a very strong correlation with churn, which suggests customer churn depends on multiple factors.

---

## What I Learned

This project helped me learn:

- How to perform Exploratory Data Analysis (EDA)
- How to visualize categorical and numerical data
- How to compare churn across different customer groups
- How to create and understand a correlation heatmap
- How to convert data observations into business insights

---

## Conclusion

EDA helped me understand the dataset before applying Machine Learning. It also showed how visualizations can uncover patterns that are difficult to notice by looking at raw data alone.