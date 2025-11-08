# Scale.py

import pandas 
from sklearn import linear_model
from sklearn.preprocessing import StandardScaler
scale = StandardScaler()

df = pandas.read_csv('data.csv')

x = df[['weight', 'volume']]

scaledx = scale.fit_transform(x)

print(scaledx)