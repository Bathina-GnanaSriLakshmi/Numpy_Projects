# Linear Regression from Scratch using NumPy

## Overview

This project implements **Simple Linear Regression** from scratch using **NumPy** without using any machine learning libraries such as scikit-learn.

The program calculates the **best fit line** for a given dataset using the **Least Squares Method** and predicts output values for new inputs.

The relationship between the variables is modeled using the equation:

y = mx + b

Where:

* **m** = slope of the regression line
* **b** = intercept
* **x** = independent variable (hours studied)
* **y** = dependent variable (marks secured)

---

## Features

* Accepts input data for hours studied and marks secured
* Calculates slope (m) and intercept (b)
* Builds the regression equation
* Predicts marks for a new number of study hours
* Implemented using **NumPy vectorized operations**

---

## Technologies Used

* Python
* NumPy

---

## How It Works

The slope and intercept are calculated using the **Least Squares formulas**:

Slope:

m = (n Σ(xy) − Σx Σy) / (n Σ(x²) − (Σx)²)

Intercept:

b = (Σy − m Σx) / n

Where:

* **n** = number of data points
* **Σx** = sum of x values
* **Σy** = sum of y values
* **Σxy** = sum of product of x and y
* **Σx²** = sum of squared x values

---
