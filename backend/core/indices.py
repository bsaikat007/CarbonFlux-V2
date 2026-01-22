"""
Vegetation Indices Module (V2).
Extended spectral indices for advanced analysis.
"""

import numpy as np

def compute_gli(red: np.ndarray, green: np.ndarray, blue: np.ndarray) -> np.ndarray:
    """Green Leaf Index"""
    top = (2 * green) - red - blue
    bot = (2 * green) + red + blue
    mask = bot == 0
    bot[mask] = 1.0
    val = top / bot
    val[mask] = 0
    return np.clip(val, -1.0, 1.0)

def compute_vari(red: np.ndarray, green: np.ndarray, blue: np.ndarray) -> np.ndarray:
    """Visible Atmospherically Resistant Index"""
    top = green - red
    bot = green + red - blue
    mask = bot == 0
    bot[mask] = 1.0
    val = top / bot
    val[mask] = 0
    return np.clip(val, -1.0, 1.0)

def compute_exg(red: np.ndarray, green: np.ndarray, blue: np.ndarray) -> np.ndarray:
    """Excess Green"""
    return (2 * green) - red - blue

def compute_tgi(red: np.ndarray, green: np.ndarray, blue: np.ndarray) -> np.ndarray:
    """Triangular Greenness Index (Approximation for RGB)"""
    # TGI = -0.5 * (190 * (R - G) - 120 * (R - B))
    # Simplified weights
    return -0.5 * ((red - green) - (red - blue))

def compute_ngrdi(red: np.ndarray, green: np.ndarray, blue: np.ndarray) -> np.ndarray:
    """Normalized Green Red Difference Index"""
    top = green - red
    bot = green + red
    mask = bot == 0
    bot[mask] = 1.0
    val = top / bot
    val[mask] = 0
    return np.clip(val, -1.0, 1.0)

def compute_exr(red: np.ndarray, green: np.ndarray, blue: np.ndarray) -> np.ndarray:
    """Excess Red"""
    return (1.4 * red) - green

def compute_exb(red: np.ndarray, green: np.ndarray, blue: np.ndarray) -> np.ndarray:
    """Excess Blue"""
    return (1.4 * blue) - green
