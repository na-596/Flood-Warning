import numpy as np
import matplotlib.pyplot as plt
import matplotlib

def polyfit(dates, levels, p):
    x = matplotlib.dates.date2num(dates)
    y = levels
    p_coeff = np.polyfit(x, y, p)
    poly = np.poly1d(p_coeff)

# Plot original data points
    plt.plot(x, y, '.')
    plt.plot(x, poly(x))
    i=0
    while i < len(x):
        print(poly(x), x[i+1]-x[i])
        i+=1