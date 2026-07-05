import pandas as pd
df = pd.read_csv('customer_shopping_behavior.csv.txt', encoding='utf-16', sep='\t')
print(df.head())
print(df.info())
print(df.describe(include='all'))
print(df.isnull().sum())
df.columns=df.columns.str.lower()
print(df.columns)
df.columns=df.columns.str.replace(' ','_')
df=df.rename(columns={'purchase_amount_(usd)':'purchase_amount'})
print(df.columns)
df['review_rating']=df.groupby('category')['review_rating'].transform(lambda x:x.fillna(x.median()) )
print(df.isnull().sum())
#create column age group
labels=['young_adult','adult','middle_aged','senior']
df['age_group']=pd.qcut(df['age'],q=4,labels=labels)
print(df[['age','age_group']].head(15))
# create column purchase_frequency_days
frequency_mapping ={
    'Fortnightly':14,
    'Weekly':7,
    'Monthly':30,
    'Quarterly':90,
    'Bi-Weekly':14,
    'Annually':365,
    'Every 3 Months':90
}
df['purchase_frequency_days']=df['frequency_of_purchases'].map(frequency_mapping)
print(df[['purchase_frequency_days','frequency_of_purchases']].head(15))
print(df[['discount_applied','promo_code_used']].head(15))
print((df['discount_applied']==df['promo_code_used']).all())
df=df.drop('promo_code_used',axis=1)
print(df.columns)

import mysql.connector

connection= mysql.connector.connect(
    host ="localhost",
    user="root",
    password="H@bIb93633"
)
print("connected sucessfully to db!") 







from sqlalchemy import create_engine
engine= create_engine(
    "mysql+pymysql://root:H%40bIb93633@localhost/customer_behavior_db"
)



df.to_sql(
    name="customer_behavior",
    con=engine,
    if_exists="replace",
    index=False
)
print("Data uploaded Sucessfully!")



