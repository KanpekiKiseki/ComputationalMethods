# --- coding: utf-8 -*-
"""
TITLE = Polynomial Fitting
DATE  = 2026.10.10
_____________________________________________________________________
DESCRIPTION:
Demonstrate creation of a finite difference approximation through polynomial fitting.
Demonstrate creation of a Newton-Cotes integral approximation through polynomial fitting.
Find an application of polynomial regression from your personal experience and write a code which applies to this scenario.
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
import matplotlib.pyplot as plt
import numpy as np
import os

# * CONSTANTS *
# ? ================================================================ ?
POSITION_VALUES = np.array([0, 1, 2])
FUNCTION_VALUES = POSITION_VALUES**2

SMOOTH_REYNOLDS = np.array([114244.838920, 152492.024124, 195043.409277, 238472.757148, 281315.654598, 322018.083972, 361180.163871, 376468.868018])
SMOOTH_DRAG = np.array([0.470078443, 0.504631969, 0.498709201, 0.491552312, 0.477919639, 0.466390994, 0.442870464, 0.376245737])

ROUGH_REYNOLDS = np.array([113278.425841, 151202.072753, 193422.882346, 236562.806362, 277362.277839, 315636.494074, 352050.479291, 385601.886511])
ROUGH_DRAG = np.array([0.317933379, 0.352424486, 0.357825731, 0.359574029, 0.362777214, 0.368850269, 0.371031401, 0.374100357])


# * FUNCTION *
# ? ================================================================ ?

def finite_difference_construction(position_values: np.ndarray, function_values: np.ndarray) -> tuple[np.ndarray, float, float]:
    """
    Construct finite difference formula using polynomial fitting
    
    Args:
        position_values (np.ndarray): positions of the points.
        function_values (np.ndarray): function at points.

    Returns:
        polynomial_coefficient (np.ndarray): coefficients of the fitted polynomial.
        first_derivative (float): first derivative at the first point.
        second_derivative (float): second derivative at the first point.
    """
    position_values = np.asarray(position_values)
    function_values = np.asarray(function_values)
    
    # ! EQUATION 9 FROM HANDOUT !
    center_position = position_values[1]
    
    # ! EQUATION 10 & 11 FROM HANDOUT !
    coefficient_matrix = np.vander(center_position - position_values, N=3, increasing=True)
    
    # ! EQUATION 12 FROM HANDOUT !
    polynomial_coefficient = np.linalg.solve(coefficient_matrix, function_values)
    
    # ! EQUATION 13, 14, & 15 FROM HANDOUT !
    first_derivative = -polynomial_coefficient[1]
    
    # ! EQUATION 16, 17, & 18 FROM HANDOUT !
    second_derivative = 2 * polynomial_coefficient[2]
    
    
    return polynomial_coefficient, first_derivative, second_derivative


def newton_cotes_construction(position_values: np.ndarray, function_values: np.ndarray) -> tuple[np.ndarray, float]:
    """
    Construct Newton-Cotes formula using polynomial fitting
    
    Args:
        position_values (np.ndarray): positions of the points.
        function_values (np.ndarray): function at points.
    
    Returns:
        polynomial_coefficients (np.ndarray): fitted polynomial coefficients.
        approximate_integral (float): approximate integral.
    """
    position_values = np.asarray(position_values)
    function_values = np.asarray(function_values)
    
    # ! EQUATION 4 FROM HANDOUT !
    vandermonde = np.vander(position_values, N=3, increasing=True)
    
    # ! EQUATION 5 FROM HANDOUT !
    polynomial_coefficients = np.linalg.solve(vandermonde, function_values)
    
    # ! EQUATION 6 FROM HANDOUT !
    lower = position_values[0]
    upper = position_values[-1]
    
    # ! EQUATION 7 FROM HANDOUT !
    approximate_integral = sum(polynomial_coefficients[polynomial_order] * (upper**(polynomial_order + 1) - lower**(polynomial_order + 1)) / (polynomial_order + 1) for polynomial_order in range(len(polynomial_coefficients)))
    
    
    return polynomial_coefficients, approximate_integral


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


def plot_sphere_drag_figure(smooth_reynolds: np.ndarray, smooth_drag: np.ndarray, smooth_polynomial: np.ndarray, smooth_determination: np.ndarray, 
                            rough_reynolds: np.ndarray, rough_drag: np.ndarray, rough_polynomial: np.ndarray, rough_determination: np.ndarray) -> plt.Figure:
    """
    Plot smooth and rough sphere drag data and polynomial regression curve.
    
    Args:
        smooth_reynolds (np.ndarray): Smooth sphere Reynolds numbers.
        smooth_drag (np.ndarray): Smooth sphere drag coefficients.
        smooth_polynomial (np.ndarray): Smooth sphere polynomial fit.
        smooth_determination (np.ndarray): Smooth sphere R^2.
        rough_reynolds (np.ndarray): Rough sphere Reynolds numbers.
        rough_drag (np.ndarray): Rough sphere drag coefficients.
        rough_polynomial (np.ndarray): Rough sphere polynomial fit.
        rough_determination (np.ndarray): Rough sphere R^2.
    
    
    Returns:
    sphere_drag_figure (plt.Figure) ➜ Matplotlib figure containing experimental data and regression curves.    
    """
    sphere_drag_figure, sphere_drag_axes = setup_figure()
    
    sphere_drag_axes.set_xlabel("Reynolds Number, Re [-]")
    sphere_drag_axes.set_ylabel("Drag Coefficient, $C_D$ [-]")
    
    sphere_drag_axes.plot(smooth_reynolds, smooth_drag, color='#BF55FF', marker='+', linestyle='None', label='Smooth')
    sphere_drag_axes.plot(rough_reynolds, rough_drag, color="#450075", marker='x', linestyle='None', label='Rough')
    
    smooth_regression_reynolds, smooth_regression_drag = compute_regression_values(smooth_reynolds, smooth_polynomial)
    rough_regression_reynolds, rough_regression_drag = compute_regression_values(rough_reynolds, rough_polynomial)
    
    smooth_fit_label = ("Smooth Fit\n"
                        rf"| $R^2$ = {smooth_determination:.2f}")
    rough_fit_label = ("Rough Fit\n"
                       rf"| $R^2$ = {rough_determination:.2f}")
    
    sphere_drag_axes.plot(smooth_regression_reynolds, smooth_regression_drag, color='#FF9000', linestyle='-', label=smooth_fit_label)
    sphere_drag_axes.plot(rough_regression_reynolds, rough_regression_drag, color='#FF9000', linestyle='--', label=rough_fit_label)
    
    sphere_drag_axes.legend()
    
    
    return sphere_drag_figure


def polynomial_regression(reynolds_number: np.ndarray, drag_coefficient: np.ndarray) -> tuple[np.ndarray, float]:
    """
    Perform second order polynomial regression.
    
    Args:
        reynolds_number (np.ndarray): Reynolds numbers.
        drag_coefficient (np.ndarray): Drag coefficients.
    
    
    Returns:
        polynomial_coefficients (np.ndarray) ➜ Coefficients of the fitted polynomial.
        coefficient_determination (float) ➜ R^2 value of the fit.
    """
    vandermonde = np.vander(reynolds_number, N=3, increasing=True)
    
    polynomial_coefficients, _, _, _ = np.linalg.lstsq(vandermonde, drag_coefficient, rcond=None)
    
    predicted_coefficients = vandermonde @ polynomial_coefficients
    
    residual_error = np.sum((drag_coefficient - predicted_coefficients)**2)
    total_error = np.sum((drag_coefficient - np.mean(drag_coefficient))**2)

    coefficient_determination = 1 - residual_error / total_error
    
    
    return polynomial_coefficients, coefficient_determination


def compute_regression_values(reynolds_number: np.ndarray, polynomial_coefficients: np.ndarray) -> tuple[np.ndarray,np.ndarray]:
    """
    Compute regression values for a polynomial fit.
    
    Args:
        reynolds_number (np.ndarray): Reynolds numbers.
        polynomial_coefficients (np.ndarray): Polynomial coefficients.
    
    
    Returns:
        regression_reynolds (np.ndarray) ➜ Reynolds numbers for regression.
        regression_drag (np.ndarray) ➜ Drag coefficients for regression.
    """
    regression_reynolds = np.linspace(np.min(reynolds_number), np.max(reynolds_number), 200)
    
    regression_drag = np.polyval(polynomial_coefficients[::-1], regression_reynolds)
    
    
    return regression_reynolds, regression_drag
    

# * MAIN *
# ? ================================================================ ?

def main():
    """
    Demonstrates finite difference and Newton-Cotes methods.
    """
    # ! RESULTS 1 - FINITE DIFFERENCE !
    polynomial_coefficient, first_derivative, second_derivative = finite_difference_construction(POSITION_VALUES, FUNCTION_VALUES)

    print("Result 1 - Demonstrate creation of a finite difference approximation through polynomial fitting.")
    print("Polynomial coefficients:", polynomial_coefficient)
    print("First derivative:", first_derivative)
    print("Second derivative:", second_derivative)
    
    # ! RESULTS 2 - NEWTON-COTES !
    polynomial_coefficients, approximate_integral = newton_cotes_construction(POSITION_VALUES, FUNCTION_VALUES)
    
    print("\nResult 2 - Demonstrate creation of a Newton-Cotes integral approximation through polynomial fitting.")
    print("Polynomial coefficients:", polynomial_coefficients)
    print("Approximate integral:", approximate_integral)
    
    # ! BONUS RESULT - 1 - INITIATIVE ACTIVITY
    smooth_coefficients, smooth_determination = polynomial_regression(SMOOTH_REYNOLDS, SMOOTH_DRAG)
    rough_coefficients, rough_determination = polynomial_regression(ROUGH_REYNOLDS, ROUGH_DRAG)
    
    sphere_drag_figure = plot_sphere_drag_figure(SMOOTH_REYNOLDS, SMOOTH_DRAG, smooth_coefficients, smooth_determination, ROUGH_REYNOLDS, ROUGH_DRAG, rough_coefficients, rough_determination)
    
    print("\nBOUNUS RESULT 1 - SPHERE DRAG POLYNOMIAL REGRESSION")
    print("Smooth coefficients:", smooth_coefficients)
    print("Rough coefficients:", rough_coefficients)
    print("Smooth coefficient of determination:", smooth_determination)
    print("Rough coefficient of determination:", rough_determination)
    
    # Create dictionary to store results
    figure_dictionary = os.path.join(os.path.dirname(__file__), '..', 'output')
    os.makedirs(figure_dictionary, exist_ok=True)
    
    # Save figure as PDF
    figure_file_path = os.path.join(figure_dictionary, "sphere_drag_figure.pdf")
    sphere_drag_figure.savefig(figure_file_path)
    
    # Success message
    print(f"\n✅ Sphere drag figure saved successfully at: {figure_file_path}")
        
        
# * EXECUTE *
# ? ================================================================ ?
if __name__ == "__main__":
    main()