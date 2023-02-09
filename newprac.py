import numpy as np
import matplotlib.pyplot as plt

def polyfit(dates, levels, p):

    x = dates
    y = levels
    p_coeff = np.polyfit(x, y, p)
    poly = np.poly1d(p_coeff)
    x1 = np.linspace(x[0], x[-1], 10)
    return x1, poly(x1)

f = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
g = [0.1, 0.09, 0.23, 0.34, 0.78, 0.74, 0.43, 0.31, 0.01, -0.05]

polyfit(f, g, 3)