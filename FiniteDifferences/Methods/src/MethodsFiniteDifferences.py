# --- coding: utf-8 -*-
"""
TITLE = [INSERT TITLE HERE]
DATE  = 2026.01.01
_____________________________________________________________________
DESCRIPTION:
Insert Description Here
_____________________________________________________________________
DISCLAIMER:
- Portions of this code were developed with AI autocomplete tools.
- These tools were used to improve coding efficiency and syntax accuracy.
_____________________________________________________________________
AUTHOR: [Author]
"""

# * IMPORTS *
# ? ================================================================ ?

# ! PYTHON TEMPLATES & LIBRARIES !
import numpy as np
import matplotlib.pyplot as plt
import scipy.sparse as sp

# ! PROJECT MODULES !


# * VARIABLES *
# ? ================================================================ ?
LENGTH = 10             # M
NUM_POINTS = 100       # Number of points for discretization
CONDUCTIVITY = 50.0     # W/m-K
SOURCE_TERM = 25.0    # W/m^3

BOUNDARY_LEFT = 0.0
BOUNDARY_RIGHT = 50.0

# * FUNCTION *
# ? ================================================================ ?

def function_name():
    """
    Summary of what the function does
    
    Args:
    
    
    Returns:
    
    
    Raises:
    """
    
    
    
    pass


# * CLASSES *
# ? ================================================================ ?

class ClassName:
    """
    Summary of what the class does
    
    Args:
    
    
    Returns:
    
    
    Raises:
    """
    
    def __init__(self):
        """
        Initializes a new instance of the ClassName class.
        
        Args:
            - self (ClassName): The instance of the class.
        
        Returns:
            
        
        Raises:
        """
        
        
        pass

    def method_name(self):
        """
        Summary of what the method does
        
        Args:
            - self (ClassName): The instance of the class.
        
        Returns:
        
        
        Raises:
        """
        
        
        
        pass


# * MAIN *
# ? ================================================================ ?

def main():
    """
    Summary of what the main does
    
    Args:
    
    
    Returns:
    
    
    Raises:
    """
    
    
    x = np.linspace(0, LENGTH, NUM_POINTS)
    K = sp.dok_array((NUM_POINTS, NUM_POINTS))
    b = np.zeros(NUM_POINTS)
    
    # Linear System
    for i in range(1, NUM_POINTS-1):
        delta_e = x[i+1] - x[i]
        delta_w = x[i] - x[i-1]
        delta_p = (delta_e + delta_w)/2
        K[i, i-1:i+2] = CONDUCTIVITY * np.array([1/(delta_w * delta_p), -1/(delta_w * delta_p) - 1/(delta_e * delta_p), 1/(delta_e * delta_p)])
        b[i] = -SOURCE_TERM
        
    # Boundary Conditions
    K[0, 0] = 1
    b[0] = BOUNDARY_LEFT

    K[-1, -1] = 1
    b[-1] = BOUNDARY_RIGHT
    
    # Solve Linear System
    K = K.tocsc()
    T = sp.linalg.spsolve(K, b)
    
    # Plot Results
    figure = plt.figure(layout='constrained', figsize=(8, 6))
    axes = figure.add_subplot(1, 1, 1)
    axes.set_xlabel("Position, $x$ [m]")
    axes.set_ylabel("Temperature, $T$ [C]")
    axes.plot(x, T, '-')
    plt.show()

        
        
# * EXECUTE *
# ? ================================================================ ?
if __name__ == "__main__":
    main()