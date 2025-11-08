# mean.py
import numpy as np
from scipy import stats
speed = [99,86,87,88,111,86,103,87,94,78,77,85,86]
age = [5,31,43,48,50,41,7,11,15,39,80,82,32,2,8,6,25,36,27,61,31]
x = np.mean(speed)
y = np.median(speed)
z = stats.mode(speed)
a = np.std(speed)
b = np.var(speed)
c = np.percentile(age, 90)
print(x)
print(y)
print(z)
print(a)
print(b)
print(c)