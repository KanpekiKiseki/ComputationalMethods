# --- coding: utf-8 -*-
"""
TITLE = Methods Numerical Integration
DATE  = 2026.11.16
_____________________________________________________________________
DESCRIPTION:
Recursive Integration
- Compute Archimedes constant π using integration of a quarter circle's area using recursive integration.
- Subordinate methods maybe any suitable scheme, including midpoint or trapezoidal rule.

Monte Carlo Integration
- Compute Archimedes constant π using integration of a quarter circle area using Monte Carlo sampling.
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
import matplotlib.pyplot as plt
import numpy as np
import os

# ! PROJECT MODULES !


# * VARIABLES *
# ? ================================================================ ?
LOWER_BOUND = 0.0
UPPER_BOUND = 1.0
TOLERANCE = 1.0e-3
MAXIMUM_DEPTH = 50
MONTE_CARLO_SAMPLES = 3000
RANDOM_SEED = 500

# * FUNCTION *
# ? ================================================================ ?

def setup_figure() -> tuple[plt.Figure, plt.Axes]:
    """
    General function to setup a Matplotlib figure and axes.

    Returns:
        figure (plt.Figure) ➜ A Matplotlib figure object.
        axes (plt.Axes) ➜ A Matplotlib axes object.
    """
    # Create figure
    figure = plt.figure(figsize=(6, 6))

    # Create axes
    axes = figure.add_subplot(1, 1, 1)
    axes.set_aspect('auto')
    axes.set_adjustable("datalim")
    axes.set_frame_on(True)


    return figure, axes


def create_recursive_figure(accepted_values: np.ndarray, evaluations: np.ndarray, estimated_π: float) -> plt.Figure:
    """
    Create figure for recursive integration.
    
    Args:
        accepted_values (np.ndarray): Accepted values.
        evaluations (np.ndarray): Evaluated points.
        estimated_π (float): Estimated pi.

    Returns:
        recursive_figure (plt.Figure): Figure for recursive integration.
    """
    recursive_figure, recursive_axes = setup_figure()
    
    recursive_axes.set_xlabel(r"Abscissa, $x$ [-]")
    recursive_axes.set_ylabel(r"Ordinate, $y$ [-]")
    
    positions = np.linspace(LOWER_BOUND, UPPER_BOUND, 500)
    recursive_axes.plot(positions, quarter_circle(positions), color='#450075', linestyle='-', label="Integrand")
    
    interval_endpoints = np.concatenate(([LOWER_BOUND], accepted_values[:, 1]))
    cumulative_area = np.concatenate(([0.0], np.cumsum(accepted_values[:, 2])))
    recursive_axes.plot(interval_endpoints, cumulative_area, color='#BF55FF', linestyle=':', label="Cumulative Area")
    
    evaluation_axes = recursive_axes.twinx()
    evaluation_axes.plot(evaluations[:, 0], evaluations[:, 1], color="#FF9000", marker='+', markersize=6, linestyle='None', label="Evaluations")
    evaluation_axes.set_ylabel(r"Recursion Depth, $d$ [#]")
    
    recursive_axes.legend(loc='upper left', bbox_to_anchor=(0, 1.125))
    evaluation_axes.legend(loc='upper right', bbox_to_anchor=(1, 1.08))
    
    
    return recursive_figure


def create_monte_carlo_figure(positions: np.ndarray, inside_circle: np.ndarray, estimate_π: float) -> plt.Figure:
    """
    Create figure for Monte Carlo integration.
    
    Args:
        positions (np.ndarray): Sample coordinates.
        inside_circle (np.ndarray): Mask for points inside the circle.
        estimate_π (float): Estimated pi.
    
    Returns:
        monte_carlo_figure (plt.Figure): Figure for Monte Carlo integration.
    """
    monte_carlo_figure, monte_carlo_axes = setup_figure()
    
    monte_carlo_axes.set_xlabel(r"Coordinate, $x$ [-]")
    monte_carlo_axes.set_ylabel(r"Coordinate, $y$ [-]")
    
    monte_carlo_axes.plot(positions[inside_circle, 0], positions[inside_circle, 1], color="#BF55FF", marker='+', markersize=6, linestyle='None')
    monte_carlo_axes.plot(positions[~inside_circle, 0], positions[~inside_circle, 1], color="#FF9000", marker='x', markersize=6, linestyle='None')
    
    circle_positions = np.linspace(LOWER_BOUND, UPPER_BOUND, 500)
    monte_carlo_axes.plot(circle_positions, quarter_circle(circle_positions), color="#450075", linestyle='--', linewidth=2)
    
    
    return monte_carlo_figure


def quarter_circle(position: float | np.ndarray) -> float | np.ndarray:
    """
    Evaluate the unit quarter circle height for positions between zero and one.
    
    Args:
        position (float | np.ndarray): Horizontal position(s) between 0 and 1.
        
    Returns:
        height (float | np.ndarray): Height of the quarter circle.
    """
    # ! EQUATION 1 FROM METHODS HANDOUT !
    height = np.sqrt(1.0 - np.asarray(position)**2)
    
    
    return height


# * CLASSES *
# ? ================================================================ ?
class RecursiveIntegration:
    """
    Recursive integration for quarter circle area.
    
    Attributes:
        maximum_depth (int): Max recursion depth.
        is_depth (bool): Depth flag.
        evaluations (list): Evaluated points.
        accepted_values (list): Accepted areas.
    """
    
    def __init__(self, maximum_depth: int) -> None:
        """
        Initializes a new instance of the RecursiveIntegration class.
        
        Args:
            maximum_depth (int): Maximum recursion depth.
        """
        self.maximum_depth = maximum_depth
        self.is_depth = False
        self.evaluations = []
        self.accepted_values = []


    def trapezoidal_simpson(self, lower: float, upper: float, depth: int) -> np.ndarray:
        """
        Compute Simpson's area and its estimated error relative to the trapezoidal rule.
        
        Args:
            lower (float): Lower integration bound.
            upper (float): Upper integration bound.
            depth (int): Current recursion depth.
        
        Returns:
            results (np.ndarray): Simpson's area and error estimate.
        """
        # ! EQUATION 8 FROM METHODS HANDOUT !
        midpoint = (lower + upper) / 2
        
        width = upper - lower
        lower_height = quarter_circle(lower)
        midpoint_height = quarter_circle(midpoint)
        upper_height = quarter_circle(upper)
        
        self.evaluations.extend([(lower, depth), (midpoint, depth), (upper, depth)])
        
        # ! EQUATION 13 FROM NUMERICAL INTEGRATION HANDOUT !
        trapezoidal_area = (width / 2) * (lower_height + upper_height)
        
        # ! EQUATION 14 FROM NUMERICAL INTEGRATION HANDOUT !
        simpson_area = (width / 6) * (lower_height + 4 * midpoint_height + upper_height)
        
        # ! EQUATION 7 FROM METHODS HANDOUT !
        estimated_error = abs(trapezoidal_area - simpson_area)
        
        results = np.array([simpson_area, estimated_error])

        
        return results
    

    def integrate(self, lower: float, upper: float, tolerance: float, depth: int = 0) -> np.ndarray:
        """
        Recursively integrate two halves.
        
        Args:
            lower (float): Lower bound.
            upper (float): Upper bound.
            tolerance (float): Error tolerance.
            depth (int): Current recursion depth.
        
        Returns:
            results (np.ndarray): Integrated value and error.
        """
        result = self.trapezoidal_simpson(lower, upper, depth)
        
        # ! EQUATION 9 & 10 FROM METHODS HANDOUT !
        if depth > self.maximum_depth:
            self.is_depth = True
        elif result[1] > tolerance:
            midpoint = (lower + upper) / 2
            left_results = self.integrate(lower, midpoint, tolerance / 2, depth + 1)
            right_results = self.integrate(midpoint, upper, tolerance / 2, depth + 1)
            result = left_results + right_results
            
            return result
        
        self.accepted_values.append((lower, upper, result[0]))
        
        
        return result


class MonteCarloIntegration:
    """
    Monte Carlo integration for quarter circle area.
    
    Attributes:
        samples (int): Number of samples.
        random_seed (int): Seed for RNG.
    """
    
    def __init__(self, samples: int, random_seed: int) -> None:
        """
        Initializes a new instance of the MonteCarloIntegration class.
        
        Args:
            samples (int): Number of samples.
            random_seed (int): Seed for random number generator.
        """
        self.samples = samples
        self.random_seed = random_seed


    def integrate(self) -> dict:
        """
        Generate uniform samples and count the points inside the quarter circle.

        Returns:
            area (float): Quarter circle area.
            positions (np.ndarray): Sample coordinates.
            inside_circle (np.ndarray): Mask for points inside the circle.
        """
        random_generator = np.random.default_rng(self.random_seed)
        positions = random_generator.uniform(0.0, 1.0, (self.samples, 2))
        
        # ! SECTION 3.5 FROM METHODS HANDOUT !
        radius = np.sqrt(positions[:,0]**2 + positions[:,1]**2)
        inside_circle = radius <= 1.0
        area = np.count_nonzero(inside_circle) / self.samples
        
        return area, positions, inside_circle


# * MAIN *
# ? ================================================================ ?

def main():
    """
    Compute two π estimates and display their figures.
    """
    # ? RECURSIVE INTEGRATION ?
    recursive_integration = RecursiveIntegration(MAXIMUM_DEPTH)
    recursive_values = recursive_integration.integrate(LOWER_BOUND, UPPER_BOUND, TOLERANCE)
    
    recursive_π = 4 * recursive_values[0]
    accepted_values = np.asarray(recursive_integration.accepted_values)
    evaluations = np.asarray(recursive_integration.evaluations)
    
    recursive_figure = create_recursive_figure(accepted_values, evaluations, recursive_π)
    
    # ? MONTE CARLO INTEGRATION ?
    monte_carlo = MonteCarloIntegration(MONTE_CARLO_SAMPLES, RANDOM_SEED)
    monte_carlo_area, positions, inside_circle = monte_carlo.integrate()
    monte_carlo_π = 4 * monte_carlo_area
    
    monte_carlo_figure = create_monte_carlo_figure(positions, inside_circle, monte_carlo_π)

    
    figure_directory = os.path.join(os.path.dirname(__file__), '..', "output")
    os.makedirs(figure_directory, exist_ok=True)
    
    recursive_file = os.path.join(figure_directory, "RecursiveIntegration.pdf")
    recursive_figure.savefig(recursive_file)    
    
    monte_carlo_file = os.path.join(figure_directory, "MonteCarloIntegration.pdf")
    monte_carlo_figure.savefig(monte_carlo_file)

   
# * EXECUTE *
# ? ================================================================ ?
if __name__ == "__main__":
    main()