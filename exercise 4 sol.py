# Requirements: 
# 1. Object-Oriented Structure (OOP) You must create a class called 
# SalesDataProcessor. 
# • __init__(self, filename): The class must accept the filename and load the data 
# into a pandas DataFrame (self.df) immediately upon creation. 
# 2. Data Cleaning Method (Pandas & Numpy) Add a method called clean_data(self) 
# that performs the following in this exact order: 
# • Remove Anomalies: Use numpy filtering to remove any row where Unit_Price is 
# greater than 10,000 (these are errors). 
# • Handle Refunds: Create a new column called Transaction_Type. If Quantity is 
# less than 0, label it 'Refund'. If greater than 0, label it 'Purchase'. 
# • Fix Missing Data: Fill any missing Payment_Method values with the text 
# "Unknown". 
# 3. The Complex Analysis  
# Add a method called calculate_category_volatility(self). 
# • Logic: 
# 1. Create a column Total_Amount (Quantity * Unit_Price). 
# 2. Group by Category. 
# 3. Calculate the Standard Deviation of Total_Amount for each category. 
# 4. Return the name of the Category with the highest standard deviation. 

import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt
import seaborn as sns

class SalesDataProcessor:
    def __init__(self,filename):
        self.filename = filename
        self.df = pd.read_csv(self.filename)
    #cleaning data method
    def clean_data(self):
        #remove anomalies
        self.df = self.df[self.df['Unit_Price'] <= 10000]
        #handle refunds
        self.df['Transaction_Type'] = np.where(self.df['Quantity'] < 0, 'Refund', 'Purchase')
        # self.df['Transaction_Type'] = self.df ['Quantity'].apply(lambda x: 'Refund' if x < 0 else 'Purchase')
      # fill missing payment method
        self.df['Payment_Method']= self.df['Payment_Method'].fillna("Unknown")
    def calculate_category_volatility(self):
        self.df['Total_Amount'] = self.df['Quantity'] * self.df['Unit_Price']
        Category_volatility = self.df.groupby('Category')['Total_Amount'].std() #measure way
        return Category_volatility.idxmax()
    def visualise_trend(self):
        self.df['Total_Amount'] = self.df['Quantity'] * self.df['Unit_Price']
        self.df['Date']=pd.to_datetime (self.df['Date'])
        total_monthly_sales= self.df.set_index('Date').resample('ME')['Total_Amount'].sum()
        plt.figure(figsize=(7,5))
        plt.plot(total_monthly_sales.index,total_monthly_sales.values,color='Green',marker='o',linestyle='--')
        plt.title('Monthly Revenue')
        plt.xlabel('Date')
        plt.ylabel('Total Monthly Sales')
        plt.grid(True)
        plt.show()
        
        
sales_data = SalesDataProcessor('GLOBAL SALES DATA.csv')
print(sales_data.df.head())

# print(sales_data.df[sales_data.df['Unit_Price']>10000] )
sales_data.clean_data()
sales_data.visualise_trend()
# sales_data.calculate_category_volatility()
print(sales_data.df.get('Transaction_Type').head(25))
print(sales_data.df[sales_data.df['Transaction_Type'] == 'Refund'].head(10))
print(sales_data.df[sales_data.df['Payment_Method'] == 'Unknown'].head(10))

# print(sales_data.df.get('Total_Amount').head(10))
highest_category = sales_data.calculate_category_volatility()
print("Category with highest volatility:", highest_category)