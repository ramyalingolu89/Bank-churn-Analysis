#1.Importing Libraries and Loading data

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("churn.csv")
print(df.head())
print(df.info())
df.drop(["RowNumber", "CustomerId", "Surname"], axis=1, inplace=True)
df = pd.get_dummies(df, columns=["Geography", "Gender"], drop_first=True)


#2.Exploratory Data Analysis(EDA)

print(df.describe())

#Churn Distribution
sns.countplot(x="Exited", data=df)
plt.title("Churn Count (0 = Stayed, 1 = Left)")
plt.xlabel("Exited")
plt.ylabel("Number of Customers")
plt.show()
#Age vs Churn
sns.histplot(data=df, x="Age", hue="Exited", bins=30, kde=True)
plt.title("Age Distribution by Churn")
plt.show()
#Balance vs Churn
sns.boxplot(x="Exited", y="Balance", data=df)
plt.title("Balance vs Churn")
plt.show()
#Active members vs Churn
sns.countplot(x="IsActiveMember", hue="Exited", data=df)
plt.title("Active Members vs Churn")
plt.xlabel("Is Active Member (0 = No, 1 = Yes)")
plt.show()
#Number Of Products
sns.countplot(x="NumOfProducts", hue="Exited", data=df)
plt.show()
#Geography Impact
sns.countplot(x="Geography_Germany", hue="Exited", data=df)
plt.show()

#3.Correlation Analysis

plt.figure(figsize=(12,8))
sns.heatmap(df.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

#Major Insights

'''
*Inactive customers are more likely to churn
*Customers with only 1 product churn more
*Older customers have higher churn
*High balance customers tend to leave more
*Certain regions show higher churn
*Credit score has slight impact
*Salary and credit card have little effect'''
##Churn is mainly driven by low engagement, fewer products, age, and balance.



