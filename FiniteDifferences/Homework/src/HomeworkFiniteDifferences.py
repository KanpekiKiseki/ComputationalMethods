# --- coding: utf-8 -*-
"""
TITLE = Homework Finite Difference
DATE  = 2026.09.21
_____________________________________________________________________
DESCRIPTION:
Problem 2 ➜ Table of derivative approximations using three different methods (row) and four different step sizes (columns).
Problem 3 ➜ Write a script to graphically demonstrate second order accuracy of the central difference operator from Problem 2.
                Apply the operator to an appropriate function and create a plot.
_____________________________________________________________________
DISCLAIMER:
- Portions of this code were developed with AI autocomplete tools.
- These tools were used to improve coding efficiency and syntax accuracy.
_____________________________________________________________________
AUTHOR: KizunaKiseki
"""

# * IMPORTS *
# ? ================================================================ ?

# ! PYTHON TEMPLATES & LIBRARIES !
import os
import math
import matplotlib.pyplot as plt
import numpy as np

# * VARIABLES *
# ? ================================================================ ?
EVALUATION = 10.0   
STEP_SIZES = [10**(-1), 10**(-2), 10**(-3), 10**(-4)]

COLUMN_LABELS = ["Operator", r"$h=10^{-1}$", r"$h=10^{-2}$", r"$h=10^{-3}$", r"$h=10^{-4}$"]
ROW_LABELS    = [r"$\delta_x^{+}$", r"$\delta_x^{-}$", r"$\delta_x^{\pm}$"]
HEADER_COLOR  = "#291C4D"
ROW_COLOR_1   = "#28A3BC"
ROW_COLOR_2   = "#9BDAF0"

# * FUNCTION *
# ? ================================================================ ?

def create_table_figure(derivative_approximations : dict) -> plt.Figure:
    """
    Creates a table of derivative approximations using three different methods (forward, backward, central) and four different step sizes.
    
    Args:
        derivative_approximations (dict) ➜ Dictionary containing derivative approximations for different methods and step sizes.

    Returns:
        table_figure (plt.Figure) ➜ The figure containing the table of derivative approximations.
    """
    table_figure, table_axes = plt.subplots(figsize=(8, len(STEP_SIZES) * 0.5 + 1))
    table_axes.axis('off')
    
    table_data = [
        [
            ROW_LABELS[0],
            *[f"{value:.6f}" for value in derivative_approximations["forward"]]
        ],
        [
            ROW_LABELS[1],
            *[f"{value:.6f}" for value in derivative_approximations["backward"]]
        ],
        [
            ROW_LABELS[2],
            *[f"{value:.6f}" for value in derivative_approximations["central"]]
        ]
    ]
    
    table = table_axes.table(cellText=table_data, colLabels=COLUMN_LABELS, cellLoc='center', loc='center')
    
    table.scale(1, 1.5)
    
    for (row, _), cell in table.get_celld().items():
        if row == 0:
            cell.set_facecolor(HEADER_COLOR)
            cell.get_text().set_color("white")
            cell.get_text().set_fontweight("bold")
        elif row % 2 != 0:
            cell.set_facecolor(ROW_COLOR_1)
        else:
            cell.set_facecolor(ROW_COLOR_2)
    
    table_figure.tight_layout()
    
    
    return table_figure


# * CLASSES *
# ? ================================================================ ?

class DerivativeApproximation:
    """
    Class for approximating derivatives using forward, backward, and central difference methods.
    
    Args:
        evaluation (float) ➜ The number of evaluation points.
        step_sizes (list[float]) ➜ The step size used for derivative approximations.
    
    Attributes:
        evaluation (float) ➜ Point at which the derivative is evaluated.
        step_sizes (list[float]) ➜ Step sizes used for derivative approximations.
    """
    
    def __init__(self, evaluation : float, step_sizes : list[float]) -> None:
        """
        Initializes a new instance of the DerivativeApproximation class.
        
        Args:
            evaluation (float) ➜ Point at which the derivative is evaluated.
            step_sizes (list[float]) ➜ Step sizes used for derivative approximations.
        """
        self.evaluation = evaluation
        self.step_sizes = step_sizes


    def function(self, variable : float) -> float:
        """
        Evaluates the derivative using the forward difference method.
        
        Args:
            variable (float) ➜ The variable at which the function is evaluated.
        
        Returns:
            float ➜ The evaluated function value at the given variable.
        """
        return math.cos(math.log((5 / variable) + 3))


    def forward_difference(self, step_size: float) -> float:
        """
        Evaluates the derivative using the forward difference method.
        
        Args:
            step_size (float) ➜ Step size used for derivative approximations.  
        
        Returns:
            float ➜ The evaluated derivative using the forward difference method.
        """
        return (self.function(self.evaluation + step_size) - self.function(self.evaluation)) / step_size
    
    
    def backward_difference(self, step_size: float) -> float:
        """
        Evaluates the derivative using the backward difference method.
        
        Args:
            step_size (float) ➜ Step size used for derivative approximations.
        
        Returns:
            float ➜ The evaluated derivative using the backward difference method.
        """
        return (self.function(self.evaluation) - self.function(self.evaluation - step_size)) / step_size
        
    
    def central_difference(self, step_size: float) -> float:
        """
        Evaluates the derivative using the central difference method.
        
        Args:
            step_size (float) ➜ Step size used for derivative approximations.
        
        Returns:
            float ➜ The evaluated derivative using the central difference method.
        """
        return (self.function(self.evaluation + step_size) - self.function(self.evaluation - step_size)) / (2 * step_size)

    
    def calculate_derivative_approximations(self) -> dict:
        """
        Calculates the derivative approximations using forward, backward, and central difference methods for each step size.
        
        Returns:
            dict ➜ A dictionary containing the derivative approximations for each method.
        
        """
        approximations = {
            "forward": [],
            "backward": [],
            "central": []
        }
        
        for step_size in self.step_sizes:
            approximations["forward"].append(self.forward_difference(step_size))
            approximations["backward"].append(self.backward_difference(step_size))
            approximations["central"].append(self.central_difference(step_size))
        
        
        return approximations


# * MAIN *
# ? ================================================================ ?

def main():
    """
    Summary of what the main does
    
    Args:
    
    
    Returns:
    
    
    Raises:
    """
    # ! PROBLEM 2 FROM HOMEWORK ! 
    table_values = DerivativeApproximation(EVALUATION, STEP_SIZES)
    derivative_approximations = table_values.calculate_derivative_approximations()
    
    table_figure = create_table_figure(derivative_approximations)
    
    # Create dictionary to store results
    figure_dictionary = os.path.join(os.path.dirname(__file__), '..', 'output')
    os.makedirs(figure_dictionary, exist_ok=True)
    
    # Save figure as PDF
    figure_file_path = os.path.join(figure_dictionary, "table_figure.pdf")
    table_figure.savefig(figure_file_path)
    
    # Success message
    print(f"✅ Table figure saved successfully at: {figure_file_path}")

       
        
# * EXECUTE *
# ? ================================================================ ?
if __name__ == "__main__":
    main()