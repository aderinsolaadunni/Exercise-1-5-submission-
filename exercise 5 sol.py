# Open the global_sales_data.csv file we used earlier. Your Mission: Build a model to predict if a transaction is a 'Purchase' or a 'Refund'.
# Features (X): Use Unit_Price and Quantity (Use abs() to make quantity positive, so it's not too obvious!).
# Target (y): The Transaction_Type.
# Goal: If I sell a product for $500 and the customer buys 5 of them, is it a legitimate sale?

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import numpy as np
import pandas as pd

df = pd.read_csv(r"C:\Users\PC\Documents\women techsers\PYTHON VS\GLOBAL SALES DATA.csv")
print (df.head())
# df = pd.read_csv('GLOBAL SALES DATA.csv')

df['Transaction_Type'] = np.where(df['Quantity'] < 0, 'Refund', 'Purchase')
# df['Quantity'] = df['Quantity'].abs()

X = df[['Unit_Price','Quantity']] #features 2-dimensional data frame
y = df['Transaction_Type'] #target variable

#split
X_train, X_test, y_train, y_test = train_test_split(X,y,train_size=0.3,random_state=42,stratify=y)
#train the model
model = LogisticRegression()
model.fit(X_train, y_train)
print('Model trained successfully.')

#predict
y_pred = model.predict(X_test)
print(f'The model predictions are: {y_pred}')
score = accuracy_score(y_test,y_pred)
print(f'The model accuracy is: {score*100}%')
# Example prediction for a new transaction
new_transaction = np.array([[500, -5]]) #Unit_Price of $500 and Quantity of 5
prediction = model.predict(new_transaction)
if prediction[0] == 'Purchase':
    print('The model predicts that the transaction is a legitimate Purchase.')
else:
    print('The model predicts that the transaction is a Refund.')