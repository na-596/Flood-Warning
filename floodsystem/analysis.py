import numpy as np
import matplotlib.pyplot as plt
import matplotlib

def polyfit(dates, levels, p):
    x = matplotlib.dates.date2num(dates)
    y = levels
    p_coeff = np.polyfit(x, y, p)
    poly = np.poly1d(p_coeff)
    plt.plot(x, y, '.')
    plt.plot(x, poly(x))
    return(poly, x[2] - x[1])
