import numpy as np

hours = np.array(list(map(float,input("Enter number of hours studied: ").split())))
marks = np.array(list(map(float,input("Enter number of marks secured: ").split())))

n = len(hours)
sum_x =np.sum(hours)
sum_y = np.sum(marks)
sum_xy = np.sum(hours*marks)
sum_xx = np.sum(hours*hours)

m = (n*sum_xy - sum_x*sum_y) / (n*sum_xx - sum_x**2)
b = (sum_y - m*sum_x) / n
print(f"Slope of Regression is: {m}")
print(f"Intercept of Regression is: {b}")
x = int(input("Enter number of hours studied: "))
y = m*x + b
print(f"The predicted marks are {y}")