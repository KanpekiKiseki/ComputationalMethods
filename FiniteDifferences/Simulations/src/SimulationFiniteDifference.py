# --- coding: utf-8 -*-
"""
TITLE = Finite Difference & Finite Volume Methods 
DATE  = 2026.09.30
_____________________________________________________________________
DESCRIPTION:
Compute & plot the Tokamak wall temperature for the given cooling profile using finite difference method.
Compute & plot the Tokamak wall temperature for the given cooling profile using finite volume method.
Use linear systems of equations as developed in the "Methods" activity to construct finite difference 
    operators suitable for grids with non-uniform spacing. Discuss the methods in contrast with the finite volume method.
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
CENTIMETERS_MILLIMETERS = 10.0
CENTIMETERS_METERS = 0.01
METERS_MILLIMETERS = 1000.0

LENGTH = 2.0
LENGTH_MILLIMETERS = LENGTH * CENTIMETERS_MILLIMETERS
LENGTH_METERS = LENGTH * CENTIMETERS_METERS

THERMAL_CONDUCTIVITY = 15.0  
HEAT_REMOVAL_RATE = -4.5 * 10**7

LEFT_BOUNDARY = 600.0
RIGHT_BOUNDARY = 1000.0

GRID_POINTS = [10, 25]

CLUSTER_EXPONENTS = {
    "finite_difference_uniform": 1.0,
    "finite_volume": 0.5,
    "finite_difference_nonuniform": 0.5
}


# * FUNCTION *
# ? ================================================================ ?

def setup_figure() -> tuple[plt.Figure, plt.Axes]:
    """
    General function to setup a Matplotlib figure and axes.
    
    Returns:
        figure (plt.figure) ➜ A Matplotlib figure object.
        axes (plt.axes) ➜ A Matplotlib axes object.
    """
    # Create figure
    figure, axes = plt.subplots(2, 1, figsize=(8,6), constrained_layout=True)
    
    
    return figure, axes


def create_temperature_figure(temperature_results: dict[str, np.ndarray], first_method: str, second_method: str, first_label: str, second_label: str) -> plt.Figure:
    """
    Plots the Tokamak wall temperature.
    
    Args:
        temperature_results (dict[str, np.ndarray]) ➜ A dictionary containing temperature results for different methods.
        first_method (str) ➜ The key corresponding to the first method in the temperature_results dictionary.
        second_method (str) ➜ The key corresponding to the second method in the temperature_results dictionary.
        first_label (str) ➜ The label for the first method to be used in the plot legend.
        second_label (str) ➜ The label for the second method to be used in the plot legend.
    
    Returns:
        figure (plt.Figure) ➜ A Matplotlib figure object containing the plotted temperature results.
    """
    temperature_figure, temperature_axes = setup_figure()
    
    for axes, grid_points in zip(temperature_axes, GRID_POINTS):
        first_method_temperature = temperature_results[grid_points][first_method]
        second_method_temperature = temperature_results[grid_points][second_method]
                
        axes.set_xlabel("Position, x[mm]")
        axes.set_ylabel("Temperature, T[K]")
        
        axes.plot(first_method_temperature["position"], first_method_temperature["temperature"], "+", label=first_label)
        axes.plot(second_method_temperature["position"], second_method_temperature["temperature"], "x", label=second_label)

        
        axes.legend(title=f"N = {grid_points}")
    
    
    return temperature_figure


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

class TokamakWallTemperature:
    """
    Computes the finite difference and finite volume solutions for the Tokamak wall temperature.
    Computes the finite difference for non-uniform grid spacing.
    
    Attributes:
        grid_points (int) ➜ The number of grid points for the simulation.
        cluster_exponent (float) ➜ The cluster exponent for non-uniform grid spacing.
        position (np.ndarray) ➜ The spatial grid points.
        heat_removal (np.ndarray) ➜ The calculated heat removal for the Tokamak wall.
    """
    
    def __init__(self, grid_points : int, cluster_exponent : float) -> None:
        """
        Initializes a new instance of the TokamakWallTemperature class.
        
        Args:
            grid_points (int) ➜ The number of grid points for the simulation.
            cluster_exponent (float) ➜ The cluster exponent for non-uniform grid spacing.
        """
        
        self.grid_points = grid_points
        self.cluster_exponent = cluster_exponent
        
        self.position = self.create_grid()
        self.heat_removal = self.calculate_heat_removal()
    
    
    def create_grid(self) -> np.ndarray:
        """
        Creates the spatial grid for the simulation based on the number of grid points and cluster exponent.

        Returns:
            position (np.ndarray) ➜ The spatial grid points.
        """
        node_index = np.arange(self.grid_points)
        
        # ! EQUATION 21 FROM SIMULATIONS HANDOUT !
        position = LENGTH_METERS * (node_index / (self.grid_points - 1)) ** self.cluster_exponent
        
        
        return position
    

    def calculate_heat_removal(self) -> np.ndarray:
        """
        Calculates the heat removal for the Tokamak wall based on the spatial grid.

        Returns:
            heat_removal (np.ndarray) ➜ The calculated heat removal for the Tokamak wall.
        """
        # ! EQUATION 4 FROM SIMULATIONS HANDOUT !
        heat_removal = HEAT_REMOVAL_RATE * (1 - (((2 * self.position) / LENGTH_METERS) - 1) ** 2)
        
                
        return heat_removal
    
    
    def solve_finite_difference_uniform(self) -> np.ndarray:
        """
        Solves the Tokamak wall temperature using the finite difference method for a uniform grid.

        Returns:
            temperature (np.ndarray) ➜ The computed temperature distribution for the uniform grid.
        """
        delta = self.position[1] - self.position[0]
        
        coefficient_matrix = np.zeros((self.grid_points, self.grid_points))
        source_vector = np.zeros(self.grid_points)
        
        # Apply boundary conditions
        coefficient_matrix[0, 0] = 1.0
        source_vector[0] = LEFT_BOUNDARY
        coefficient_matrix[-1, -1] = 1.0
        source_vector[-1] = RIGHT_BOUNDARY
        
        # Interior Nodes
        for node_index in range(1, self.grid_points - 1):
            
            # ! EQUATION 6 FROM SIMULATIONS HANDOUT ! 
            coefficient_matrix[node_index, node_index - 1] = (-THERMAL_CONDUCTIVITY / delta**2)
            coefficient_matrix[node_index, node_index] = 2 * (THERMAL_CONDUCTIVITY / delta**2)
            coefficient_matrix[node_index, node_index + 1] = (-THERMAL_CONDUCTIVITY / delta**2)
            source_vector[node_index] = self.heat_removal[node_index]
        
        # ! EQUATION 9 FROM SIMULATIONS HANDOUT !
        temperature = np.linalg.solve(coefficient_matrix, source_vector)
        
        
        return temperature
    
    
    def solve_finite_volume(self) -> np.ndarray:
        """
        Solves the Tokamak wall temperature using the finite volume method.
        
        Returns:
            temperature (np.ndarray) ➜ The computed temperature distribution using the finite volume method.
        """
        coefficient_matrix = np.zeros((self.grid_points, self.grid_points))
        source_vector = np.zeros(self.grid_points)
        
        # Apply boundary conditions
        coefficient_matrix[0, 0] = 1.0
        source_vector[0] = LEFT_BOUNDARY
        coefficient_matrix[-1, -1] = 1.0
        source_vector[-1] = RIGHT_BOUNDARY
        
        # Interior Nodes
        for node_index in range(1, self.grid_points - 1):
            west_position = self.position[node_index - 1]
            current_position = self.position[node_index]
            east_position = self.position[node_index + 1]
            
            west_interface = (west_position + current_position) / 2
            east_interface = (current_position + east_position) / 2
            
            # ! EQUATION 15 FROM SIMULATIONS HANDOUT ! 
            west_coefficient = - THERMAL_CONDUCTIVITY / (current_position - west_position)
            
            # ! EQUATION 16 FROM SIMULATIONS HANDOUT ! 
            east_coefficient = - THERMAL_CONDUCTIVITY / (east_position - current_position)
            
            # ! EQUATION 17 FROM SIMULATIONS HANDOUT ! 
            current_coefficient = -(west_coefficient + east_coefficient)
            
            coefficient_matrix[node_index, node_index - 1] = west_coefficient
            coefficient_matrix[node_index, node_index] = current_coefficient
            coefficient_matrix[node_index, node_index + 1] = east_coefficient
            
            # ! EQUATION 13 FROM SIMULATIONS HANDOUT !
            source_vector[node_index] = self.heat_removal[node_index] * (east_interface - west_interface)
            
        # ! EQUATION 9 FROM SIMULATIONS HANDOUT !
        temperature = np.linalg.solve(coefficient_matrix, source_vector)
        
        return temperature


    def solve_finite_difference_nonuniform(self) -> np.ndarray:
        """
        Solves the Tokamak wall temperature using the finite difference method for a non-uniform grid.
        
        Returns:
            temperature (np.ndarray) ➜ The computed temperature distribution using the finite difference method for a non-uniform grid.
        """
        coefficient_matrix = np.zeros((self.grid_points, self.grid_points))
        source_vector = np.zeros(self.grid_points)
        
        # Apply boundary conditions
        coefficient_matrix[0, 0] = 1.0
        source_vector[0] = LEFT_BOUNDARY
        coefficient_matrix[-1, -1] = 1.0
        source_vector[-1] = RIGHT_BOUNDARY
        
        # Interior Nodes
        for node_index in range(1, self.grid_points - 1):
            current_position = self.position[node_index]
            node_offsets = [self.position[node_index - 1] - current_position, 0.0, self.position[node_index + 1] - current_position]
            
            difference_approximation = DifferenceApproximation(offsets=node_offsets, derivative_order=2)
            derivative_coefficients = difference_approximation.solve_coefficients()
            
            # ! EQUATION 20 FROM SIMULATIONS HANDOUT !
            west_coefficient = (-THERMAL_CONDUCTIVITY * derivative_coefficients[0])
            current_coefficient = (-THERMAL_CONDUCTIVITY * derivative_coefficients[1])
            east_coefficient = (-THERMAL_CONDUCTIVITY * derivative_coefficients[2])

            coefficient_matrix[node_index, node_index - 1] = west_coefficient
            coefficient_matrix[node_index, node_index] = current_coefficient
            coefficient_matrix[node_index, node_index + 1] = east_coefficient
            source_vector[node_index] = self.heat_removal[node_index]
            
        # ! EQUATION 9 FROM SIMULATIONS HANDOUT !
        temperature = np.linalg.solve(coefficient_matrix, source_vector)
        
        
        return temperature
            

# * MAIN *
# ? ================================================================ ?

def main():
    """
    Solves and plots the Tokamak wall temperature distribution using finite difference 
    methods and finite volume methods for uniform and non-uniform grid spacing.
    """
    # Initialize temperature results dictionary
    temperature_results = {}
    
    # Initialize figure dictionary
    figure_results = {}
    
    for grid_point in GRID_POINTS:
        
        temperature_results[grid_point] = {}
        
        # ? UNIFORM FINITE DIFFERENCE METHOD ?
        finite_difference_uniform = TokamakWallTemperature(
            grid_points=grid_point,
            cluster_exponent=CLUSTER_EXPONENTS["finite_difference_uniform"]
        )
        
        finite_difference_uniform_temperature = finite_difference_uniform.solve_finite_difference_uniform()
        
        temperature_results[grid_point]["finite_difference_uniform"] = {
            "position": finite_difference_uniform.position * METERS_MILLIMETERS,
            "temperature": finite_difference_uniform_temperature
        }
        
        # ? FINITE VOLUME METHOD ?
        finite_volume = TokamakWallTemperature(
            grid_points=grid_point,
            cluster_exponent=CLUSTER_EXPONENTS["finite_volume"]
        )
        
        finite_volume_temperature = finite_volume.solve_finite_volume()
        
        temperature_results[grid_point]["finite_volume"] = {
            "position": finite_volume.position * METERS_MILLIMETERS,
            "temperature": finite_volume_temperature
        }

        # ? NONUNIFORM FINITE DIFFERENCE METHOD ?
        finite_difference_non_uniform = TokamakWallTemperature(
            grid_points=grid_point,
            cluster_exponent=CLUSTER_EXPONENTS["finite_difference_nonuniform"]
        )
        
        finite_difference_non_uniform_temperature = finite_difference_non_uniform.solve_finite_difference_nonuniform()
        
        temperature_results[grid_point]["finite_difference_nonuniform"] = {
            "position": finite_difference_non_uniform.position * METERS_MILLIMETERS,
            "temperature": finite_difference_non_uniform_temperature
        }
    
    
    figure_results["uniform_figure"] = create_temperature_figure(temperature_results, first_method="finite_difference_uniform", second_method="finite_volume", first_label="FDM", second_label="FVM")
    figure_results["nonuniform_figure"] = create_temperature_figure(temperature_results, first_method="finite_difference_nonuniform", second_method="finite_volume", first_label="FDM", second_label="FVM")
    
    figure_dictionary = os.path.join(os.path.dirname(__file__), '..', 'output')
    os.makedirs(figure_dictionary, exist_ok=True)
    
    for figure_name, figure in figure_results.items():
        figure_path = os.path.join(figure_dictionary, f"{figure_name}.pdf")
        figure.savefig(figure_path)
        
        print (f"✅ {figure_name} saved to {figure_path}")
    


# * EXECUTE *
# ? ================================================================ ?
if __name__ == "__main__":
    main()