import pandas as pd

df=pd.read_csv('C:\\Users\\Lenovo\\OneDrive\\Desktop\\FRAUD_DETECTION\\data\\bank_fraud-selected-columns.csv')
df.head()
df.info()
df.describe()
df.shape
df.isnull
df.isnull().sum()
print(df["fraud_type"].value_counts(dropna=False))
df.drop_duplicates(inplace=True)
print(df["is_fraud"].value_counts())
print(df["is_fraud"].value_counts(normalize=True) * 100)
print(df.columns.tolist())