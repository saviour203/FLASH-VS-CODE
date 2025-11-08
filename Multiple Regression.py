# Multiple Regression.py

import pandas
from sklearn import linear_model

df = pandas.read_csv("data.csv")

x = df[['Weight', 'Volume']]
y = df['C02']

regr = linear_model.linearRegression()
regr.fit(x,y)

#predict the C02 emission of a car where the weight is 2300kg, and the volume is 1300cm:
predictedC02 = regr.predict([[2300, 1300]])

print(predictedC02)