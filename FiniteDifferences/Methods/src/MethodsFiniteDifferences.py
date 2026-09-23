# --- coding: utf-8 -*-
"""
TITLE = Construct Difference Approximations
DATE  = 2026.09.23
_____________________________________________________________________
DESCRIPTION:
Construct finite difference approximations using linear systems 
of Taylor series error terms to construct finite difference 
approximations for any node arrangement.    
_____________________________________________________________________
DISCLAIMER:
- Portions of this code were developed with AI autocomplete tools.
- These tools were used to improve coding efficiency and syntax accuracy.
_____________________________________________________________________
AUTHOR: KizunaKiskei
"""

# * IMPORTS *
# ? ================================================================ ?

# ! PYTHON TEMPLATES & LIBRARIES !
import os
import math
import numpy as np
import matplotlib.pyplot as plt


# * VARIABLES *
# ? ================================================================ ?
NODE_ARRANGEMENT = {
    "Forward":  [0.0, 1.0, 2.0, 3.0, 4.0],
    "Backward": [-4.0, -3.0, -2.0, -1.0, 0.0],
    "Centered": [-1.0, 0.0, 1.0]
}

PLOT_STYLE = {
    "Forward": ("tab:green", "////"),
    "Backward": ("tab:blue", "\\\\"),
    "Centered": ("tab:orange", "||||")
}

COLUMN_LABELS = [
    ("first_derivative", r"$b_i \sum [b_i f_i] \approx \frac{d^1f}{dx^1}$"),
    ("second_derivative", r"$b_i \sum [b_i f_i] \approx \frac{d^2f}{dx^2}$"),
]


# * FUNCTION *
# ? ================================================================ ?

def setup_figure() -> tuple[plt.figure, plt.axes]:
    """
    General function to setup a Matplotlib figure and axes.
    
    Returns:
        figure (plt.figure) ➜ A Matplotlib figure object.
        axes (plt.axes) ➜ A Matplotlib axes object.
    """
    figure, axes = plt.subplots(2, 1, figsize=(12, 6), sharex=True, constrained_layout=True)


    return figure, axes


def plot_finite_difference_figure(coefficient_results : dict) -> plt.figure:
    """
    Plots forward, backward, and central finite difference coefficients as bars for first and second-order derivatives.
    
    Args:
        coefficient_results (dict) ➜ A dictionary containing finite difference coefficients for different node arrangements and derivative orders.
    
    
    Returns:
        finite_difference_figure (plt.figure) ➜ The Matplotlib figure object containing the finite difference plot.
    """
    finite_difference_figure, finite_difference_axes = setup_figure()

    # Plot finite difference coefficients for each derivative and node arrangement
    for axes, (derivative, y_label) in zip(finite_difference_axes, COLUMN_LABELS):
        
        # Plot bars for each node arrangement within the current derivative's subplot
        for node_arrangement, offsets in NODE_ARRANGEMENT.items():
            
            # Retrieve the color and hatch pattern for the current node arrangement
            color, hatch = PLOT_STYLE[node_arrangement]
            axes.bar(
                offsets,
                coefficient_results[node_arrangement][derivative],
                width=0.75,
                facecolor='white',
                edgecolor=color,
                hatch=hatch, 
                label=node_arrangement
            )

        axes.axhline(0, color='black', linewidth=2)
        axes.axvline(0, color='black', linewidth=2)
        
        axes.set_yscale('symlog', base=2)
        axes.set_ylabel(y_label)
        
    finite_difference_axes[-1].set_xlabel(r"Position, $\Delta x$ [-]")
    finite_difference_axes[0].legend()
    

    return finite_difference_figure


# * CLASSES *
# ? ================================================================ ?

class DifferenceApproximation:
    """
    Class for constructing finite difference approximations for derivatives of any order based on node offsets.
    
    Attributes:
        offsets (list[float]) ➜ The offsets of the nodes relative to the point of interest.
        derivative_order (int) ➜ The order of the derivative for which the finite difference approximation is constructed.
    """
    
    def __init__(self, offsets: list[float], derivative_order: int) -> None:
        """
        Initializes a new instance of the DifferenceApproximation class.
        
        Args:
            offsets (list[float]) ➜ The offsets of the nodes relative to the point of interest.
            derivative_order (int) ➜ The order of the derivative for which the finite difference approximation is constructed.
        """
        self.offsets = np.asarray(offsets)
        self.derivative_order = derivative_order
        

    def solve_coefficients(self) -> np.ndarray:
        """
        Solve the finite difference coefficients for the given offsets and derivative order.
        
        Returns:
            coefficients (np.ndarray) ➜ The finite difference coefficients for the given offsets and derivative order.
        """
        nodes = len(self.offsets)
        
        # Initialize the coefficients and target vectors for solving the linear system
        coefficients = np.zeros(nodes)
        target = np.zeros(nodes)
        
        # ! EQUATION 3 FROM METHODS HANDOUT !
        taylor_matrix = [ [offset**n / math.factorial(n) for offset in self.offsets] for n in range(nodes) ]
        
        target[self.derivative_order] = 1
        
        # ! EQUATION 8 FROM METHODS HANDOUT !
        coefficients = np.linalg.solve(taylor_matrix, target)
        
        
        return coefficients


# * MAIN *
# ? ================================================================ ?

def main():
    """
    Solves and plots finite difference coefficients for various node arrangements.
    """
    # Initialize coefficient results dictionary
    coefficient_results = {}
    
    # Solve finite difference coefficients for each node arrangement
    for arrangement, offsets in NODE_ARRANGEMENT.items():
        coefficient_results[arrangement] = {
            "first_derivative": DifferenceApproximation(offsets, derivative_order=1).solve_coefficients(),
            "second_derivative": DifferenceApproximation(offsets, derivative_order=2).solve_coefficients()
        }
    
    finite_difference_figure = plot_finite_difference_figure(coefficient_results)
    
    
    # Create dictionary to store results
    figure_dictionary = os.path.join(os.path.dirname(__file__), '..', 'output')
    os.makedirs(figure_dictionary, exist_ok=True)
    
    # Save finite difference figure
    finite_difference_figure_path = os.path.join(figure_dictionary, "finite_difference_figure.pdf")
    finite_difference_figure.savefig(finite_difference_figure_path)
    
    # Success message for saving finite difference figure
    print(f"✅ finite difference figure saved successfully at: {finite_difference_figure_path}")

            
        
# * EXECUTE *
# ? ================================================================ ?
if __name__ == "__main__":
    main()