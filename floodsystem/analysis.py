import numpy as np
import matplotlib.pyplot as plt
import matplotlib

def polyfit(dates, levels, p):
    x = matplotlib.dates.date2num(dates)
    y = levels
    p_coeff = np.polyfit(x, y, p)
    poly = np.poly1d(p_coeff)
    print(poly)
    print("d0:", x[1] - x[2])
