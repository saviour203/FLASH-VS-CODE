# coefficient.py

import pandas
from sklearn import linear_model

df = pandas.read_csv("data.csv")

x = df[['weight', 'volume']]
y = df['C02']

regr = linear_model.linearRgression()
regr.fit(x,y)

print(regr.coef_)