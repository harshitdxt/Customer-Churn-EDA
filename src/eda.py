# Import required libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/Bank Customer Churn Prediction.csv")

print("\nFirst 5 Records")
print(df.head())

print("\nDataset Shape")
print(df.shape)

print("\nColumn Names")
print(df.columns)

print("\nDataset Information")
df.info()

print("\nSummary Statistics")
print(df.describe())

print("\nMissing Values")
print(df.isnull().sum())

print("\nCustomer Churn Distribution")
print(df["churn"].value_counts())


print("\nCountry Distribution")
print(df["country"].value_counts())

# Graph of country distribution
plt.figure(figsize=(6, 4))
sns.countplot(data=df, x="country")

plt.title("Customer Distribution by Country")
plt.xlabel("Country")
plt.ylabel("Number of Customers")
plt.savefig("output/charts/country_distribution.png")
plt.show()

#gender distribution
print("\nGender Distribution")
print(df["gender"].value_counts())


#gender distribution graph
plt.figure(figsize=(6, 4))
sns.countplot(data=df, x="gender")

plt.title("Customer Distribution by Gender")
plt.xlabel("Gender")
plt.ylabel("Number of Customers")
plt.savefig("output/charts/gender_distribution.png")
plt.show()


#age statistics
print("\nAge Statistics")
print(df["age"].describe())

plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="age", bins=20)
plt.title("Age Distribution of Customers")
plt.xlabel("Age")
plt.ylabel("Number of Customers")
plt.savefig("output/charts/age_distribution.png")
plt.show()


# Credit Card Score
print("\nCredit Score Statistics")
print(df["credit_score"].describe())

plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="credit_score", bins=20)
plt.title("Credit Score Distribution")
plt.xlabel("Credit Score")
plt.ylabel("Number of Customers")
plt.savefig("output/charts/credit_score_distribution.png")
plt.show()


# Balance
print("\nBalance Statistics")
print(df["balance"].describe())

plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="balance", bins=20)
plt.title("Customer Balance Distribution")
plt.xlabel("Balance")
plt.ylabel("Number of Customers")
plt.savefig("output/charts/balance_distribution.png")
plt.show()

# Customer churn by country
print("\nCustomer Churn by Country")
print(pd.crosstab(df["country"], df["churn"]))

plt.figure(figsize=(7, 5))
sns.countplot(data=df, x="country", hue="churn")
plt.title("Customer Churn by Country")
plt.xlabel("Country")
plt.ylabel("Number of Customers")
plt.savefig("output/charts/churn_by_country.png")
plt.show()

# Customer churn by gender
print("\nCustomer Churn by Gender")
print(pd.crosstab(df["gender"], df["churn"]))

plt.figure(figsize=(6, 4))
sns.countplot(data=df, x="gender", hue="churn")
plt.title("Customer Churn by Gender")
plt.xlabel("Gender")
plt.ylabel("Number of Customers")
plt.savefig("output/charts/churn_by_gender.png")
plt.show()



# Customer churn by active member
print("\nCustomer Churn by Active Member")
print(pd.crosstab(df["active_member"], df["churn"]))
plt.figure(figsize=(6, 4))
sns.countplot(data=df, x="active_member", hue="churn")
plt.title("Customer Churn by Active Member")
plt.xlabel("Active Member")
plt.ylabel("Number of Customers")
plt.savefig("output/charts/churn_by_active_member.png")
plt.show()


# Customer churn by number of products
print("\nCustomer Churn by Number of Products")
print(pd.crosstab(df["products_number"], df["churn"]))
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x="products_number", hue="churn")
plt.title("Customer Churn by Number of Products")
plt.xlabel("Number of Products")
plt.ylabel("Number of Customers")
plt.savefig("output/charts/churn_by_products.png")
plt.show()



# Customer churn by credit card
print("\nCustomer Churn by Credit Card")
print(pd.crosstab(df["credit_card"], df["churn"]))
plt.figure(figsize=(6, 4))
sns.countplot(data=df, x="credit_card", hue="churn")
plt.title("Customer Churn by Credit Card")
plt.xlabel("Credit Card")
plt.ylabel("Number of Customers")
plt.savefig("output/charts/churn_by_credit_card.png")
plt.show()


# Correlation heatmap
plt.figure(figsize=(10, 8))
numeric_df = df.select_dtypes(include=["number"])
sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap")
plt.savefig("output/charts/correlation_heatmap.png")
plt.show()


# Saving the business insights
with open("output/eda_summary.txt", "w") as file:
    file.write("Exploratory Data Analysis (EDA) Summary\n")
    file.write("=" * 50 + "\n\n")
    file.write("1. France has the largest customer base, followed by Germany and Spain.\n")
    file.write("2. Male customers are slightly more than female customers.\n")
    file.write("3. Most customers are between 30 and 45 years old.\n")
    file.write("4. Most customers have a credit score between 600 and 700.\n")
    file.write("5. A large number of customers have zero account balance, while the remaining balances are mostly between 80,000 and 150,000.\n")
    file.write("6. Germany shows a higher number of churned customers compared to the other countries.\n")
    file.write("7. Female customers appear to churn more frequently than male customers.\n")
    file.write("8. Active members are less likely to churn than inactive members.\n")
    file.write("9. Customers with one product show higher churn compared to customers with two products.\n")
    file.write("10. Age has the strongest positive correlation with churn among the numerical features, although the relationship is moderate.\n")

print("\nEDA summary saved successfully!")