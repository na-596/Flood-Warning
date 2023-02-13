import numpy as np
import matplotlib.pyplot as plt

def polyfit(dates, levels, p):

    p_coeff = np.polyfit(dates, levels, p)
    poly = np.poly1d(p_coeff)
    x1 = np.linspace(dates[0], dates[-1], 20)
    list = []
    i = 0
    while i < 20:
        list.append((x1[i], poly(x1[i])))
        i += 1

    print(list)

f = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
g = [0.1, 0.09, 0.23, 0.34, 0.78, 0.74, 0.43, 0.31, 0.01, -0.05]

polyfit(f, g, 3)