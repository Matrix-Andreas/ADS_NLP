import numpy as np
from functions.detrending_method import detrending_method


def adaptive_filter(y, span=56):
    #if len(y) % 2:
    #   y=y[:-1]

    w = int(4 * np.floor(len(y)/span) + 1)
    y_dt = np.asmatrix([float(j) for j in y])
    _, y_smooth = detrending_method(y_dt, w, 1)
    
    return y_smooth.T