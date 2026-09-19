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
from typing import Callable


# * VARIABLES *
# ? ================================================================ ?
EVALUATION_2 = 10.0   
STEP_SIZES_2 = [10**(-1), 10**(-2), 10**(-3), 10**(-4)]
EVALUATION_3 = 1.0
STEP_SIZES_3 = np.logspace(-10, 0, 1000)

COLUMN_LABELS = ["Operator", r"$h=10^{-1}$", r"$h=10^{-2}$", r"$h=10^{-3}$", r"$h=10^{-4}$"]
ROW_LABELS    = [r"$\delta_x^{+}$", r"$\delta_x^{-}$", r"$\delta_x^{\pm}$"]
HEADER_COLOR  = "#291C4D"
ROW_COLOR_1   = "#28A3BC"
ROW_COLOR_2   = "#9BDAF0"

# * FUNCTION *
# ? ================================================================ ?

def setup_figure() -> tuple[plt.figure, plt.axes]:
    """
    General function to setup a Matplotlib figure and axes.
    
    Returns:
        figure (plt.figure) ➜ A Matplotlib figure object.
        axes (plt.axes) ➜ A Matplotlib axes object.
    """
    # Create figure
    figure = plt.figure()
    
    # Create axes
    axes = figure.add_subplot(1, 1, 1)
    axes.set_aspect('auto')
    axes.set_adjustable("datalim")
    axes.set_frame_on(True)


    return figure, axes


def create_table_figure(derivative_approximations : dict) -> plt.Figure:
    """
    Creates a table of derivative approximations using three different methods (forward, backward, central) and four different step sizes.
    
    Args:
        derivative_approximations (dict) ➜ Dictionary containing derivative approximations for different methods and step sizes.

    Returns:
        table_figure (plt.Figure) ➜ The figure containing the table of derivative approximations.
    """
    table_figure, table_axes = plt.subplots(figsize=(8, len(STEP_SIZES_2) * 0.5 + 1))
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


def plot_error_figure(error_data : dict) -> plt.figure:
    """
    Plots the error values from different derivative approximation methods against step sizes.
    
    Args:
        error_data (dict) ➜ Dictionary containing error values for different methods and step sizes.
        
    
    Returns:
        error_figure (plt.figure) ➜ The Matplotlib figure object containing the error plot.
    """
    error_figure, error_axes = setup_figure()
    
    error_axes.loglog(error_data["step_sizes"], error_data["errors"], linestyle='--', color='orange', label=r"$d_2c$")
    error_axes.set_xlabel("Grid Spacing, $h$ [-]")
    error_axes.set_ylabel("Derivative Error, $e$ [-]")
    error_axes.set_xticks([10**exponent for exponent in range(-10, 1, 5)])
    error_axes.set_yticks([10**exponent for exponent in range(-14, 1, 2)])


    error_axes.legend()
    error_figure.tight_layout()


    return error_figure
    
    
def function_2(variable : float) -> float:
    """
    Evaluates the function at the given variable.
    
    Args:
        variable (float) ➜ The variable at which the function is evaluated.
    
    Returns:
        float ➜ The evaluated function value at the given variable.
    """
    return math.cos(math.log((5 / variable) + 3))


def function_3(variable : float) -> float:
    """
    Evaluates the function at the given variable.
    
    Args:
        variable (float) ➜ The variable at which the function is evaluated.
    
    Returns:
        float ➜ The evaluated function value at the given variable.
    """
    return math.sin(variable)


def derivative_3(variable : float) -> float:
    """
    Evaluates the derivative of the function at the given variable.
    
    Args:
        variable (float) ➜ The variable at which the function is evaluated.
    
    Returns:
        float ➜ The evaluated derivative value at the given variable.
    """
    return math.cos(variable)


# * CLASSES *
# ? ================================================================ ?

class DerivativeApproximation:
    """
    Class for approximating derivatives using forward, backward, and central difference methods.
    
    Args:
        evaluation (float) ➜ The number of evaluation points.
        step_sizes (list[float]) ➜ The step size used for derivative approximations.
        function (Callable[[float], float]) ➜ The function for which the derivative is approximated.
        derivative (Callable[[float], float]) ➜ The derivative of the function to be evaluated.
    
    Attributes:
        evaluation (float) ➜ Point at which the function is evaluated.
        step_sizes (list[float]) ➜ Step sizes used for derivative approximations.
        function (Callable[[float], float]) ➜ The function to be evaluated.
        derivative (Callable[[float], float]) ➜ The derivative to be evaluated.
    """
    
    def __init__(self, evaluation : float, step_sizes : list[float], function: Callable[[float], float], derivative: Callable[[float], float] | None = None) -> None:
        """
        Initializes a new instance of the DerivativeApproximation class.
        
        Args:
            evaluation (float) ➜ Point at which the function is evaluated.
            step_sizes (list[float]) ➜ Step sizes used for derivative approximations.
            function (Callable[[float], float]) ➜ The function to be evaluated.
            derivative (Callable[[float], float]) ➜ The derivative to be evaluated.
        """
        self.evaluation = evaluation
        self.step_sizes = step_sizes
        self.function = function
        self.derivative = derivative
        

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


    def central_difference_error(self, step_size: float) -> float:
        """
        Evaluates the error of the central difference approximation compared to the exact derivative.
        
        Args:
            step_size (float) ➜ Step size used for derivative approximations.
        
        Returns:
            float ➜ The error of the central difference approximation.
        """
        exact_derivative = self.derivative(self.evaluation)
        approximation = self.central_difference(step_size)
        
        return abs((exact_derivative - approximation) / exact_derivative)

    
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


    def calculate_central_difference_error(self) -> dict:
        """
        Calculates the error of the central difference approximation for all step sizes.
        
        Returns:
            dict ➜ A dictionary containing the step sizes and their corresponding central difference errors.
        """
        error_results    = {
            "step_sizes": [],
            "errors": []
        }
        
        for step_size in self.step_sizes:
            error_results["step_sizes"].append(step_size)
            error_results["errors"].append(self.central_difference_error(step_size))


        return error_results
        

# * MAIN *
# ? ================================================================ ?

def main():
    """
    Main function to execute the derivative approximation and error analysis for the problems 2 & 3.
    """
    # ! PROBLEM 2 ! 
    table_values = DerivativeApproximation(EVALUATION_2, STEP_SIZES_2, function_2)
    derivative_approximations = table_values.calculate_derivative_approximations()
    
    table_figure = create_table_figure(derivative_approximations)
    
    # ! PROBLEM 3 !
    figure_values = DerivativeApproximation(EVALUATION_3, STEP_SIZES_3, function_3, derivative_3)
    error_results = figure_values.calculate_central_difference_error()
    
    error_figure = plot_error_figure(error_results) 
    
    
    # Create dictionary to store results
    figure_dictionary = os.path.join(os.path.dirname(__file__), '..', 'output')
    os.makedirs(figure_dictionary, exist_ok=True)
    
    # Save table figure as PDF
    table_figure_file_path = os.path.join(figure_dictionary, "table_figure.pdf")
    table_figure.savefig(table_figure_file_path)
    
    # Save error figure as PDF
    error_figure_file_path = os.path.join(figure_dictionary, "error_figure.pdf")
    error_figure.savefig(error_figure_file_path)
    
    # Success message for table figure
    print(f"✅ Table figure saved successfully at: {table_figure_file_path}")

    # Success message for error figure
    print(f"✅ Error figure saved successfully at: {error_figure_file_path}")

       
        
# * EXECUTE *
# ? ================================================================ ?
if __name__ == "__main__":
    main()