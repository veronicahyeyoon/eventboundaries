import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl
import math

def set_matplotlib_settings():
    plt.rcParams['axes.linewidth'] = 2
    plt.rcParams['font.size'] = 14
    plt.rcParams['axes.spines.right'] = False
    plt.rcParams['axes.spines.top'] = False
    plt.rcParams['xtick.major.width'] = 2
    plt.rcParams['ytick.major.width'] = 2
    plt.rcParams['figure.figsize'] = (5, 4)
    plt.rcParams["figure.autolayout"] = True
    mpl.rcParams['legend.loc'] = 'upper right'  # Set legend location
    mpl.rcParams['legend.fontsize'] = 'x-small'
    return


def set_matplotlib_multiplot_settings():
    plt.rcParams['axes.linewidth'] = 2
    plt.rcParams['font.size'] = 14
    plt.rcParams['axes.spines.right'] = False
    plt.rcParams['axes.spines.top'] = False
    plt.rcParams['xtick.major.width'] = 2
    plt.rcParams['ytick.major.width'] = 2
    plt.rcParams["figure.autolayout"] = True
    mpl.rcParams['legend.loc'] = 'upper right'  # Set legend location
    mpl.rcParams['legend.fontsize'] = 'x-small'
    return

# For getting square displays of some number of things to plot
def closest_factors(n):
    """
    Return a tuple (rows, cols) such that:
    - rows * cols == n
    - rows <= cols
    - The difference between rows and cols is minimized
    """
    sqrt_n = int(math.sqrt(n))
    for i in range(sqrt_n, 0, -1):
        if n % i == 0:
            return (i, n // i)
    return (1, n)  # fallback for n == 0 or 1


def get_rainbow_colormap(max_colors, dark_factor):
        cmap = plt.get_cmap('hsv')  # also 'nipy_spectral' and 'rainbow'
        color_map = {0: (0, 0, 0, 0)} # transparent a=0 background
        for i in range(0, max_colors):
            # t is in [0,1]; use HSV map, then darken by multiplying RGB by dark_factor (< 1.0 makes them darker)
            t = i / max_colors
            r, g, b, a = cmap(t)
            color_map[i+1] = (r * dark_factor, g * dark_factor, b * dark_factor, a)
        return color_map

def clip_to_uint8(floor, ceiling, img):
    img = np.minimum(img, ceiling)
    img = np.maximum(img, floor)
    return np.clip((img.astype(np.float32) - floor) / (ceiling - floor) * 255, 0, 255).astype(np.uint8)

