# --- coding: utf-8 -*-
"""
TITLE = One-Dimensional Heat Transfer
DATE  = 2026.10.07
_____________________________________________________________________
DESCRIPTION:
Plot the solution to the one-dimensional heat conduction equation over an assumed domain with reasonable property selections using classes.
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
from turtle import position
import numpy as np
import matplotlib.pyplot as plt


# * VARIABLES *
# ? ================================================================ ?
LENGTH = 1.0                    # Meters [m]
THERMAL_CONDUCTIVITY = 100.0    # Watts per meter-Kelvin [W/(m·K)]
HEAT_GENERATION = 30000.0       # Watts per cubic meter [W/m³]
BOUNDARY_LEFT = 0.0             # Degrees Celsius [°C]
BOUNDARY_RIGHT = 50.0           # Degrees Celsius [°C]

# * FUNCTION *
# ? ================================================================ ?

def setup_figure() -> tuple[plt.figure, plt.axes]:
    """
    General function to setup a Matplotlib figure and axes.
    
    Args:
        None
    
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
 

def plot_temperature_distribution(position: np.ndarray, temperature_array: np.ndarray) -> plt.figure:
    """
    Plots the temperature distribution along the one-dimensional domain.
    
    Args:
        position (np.ndarray) ➜ An array of positions along the one-dimensional domain.
        temperature_array (np.ndarray) ➜ An array of temperature values along the one-dimensional domain.
    
    Returns:
        temperature_figure (plt.figure) ➜ The Matplotlib figure object containing the plot.
    """
    # Setup figure and axes
    temperature_figure, temperature_axes = setup_figure()
    
    # Axes labels
    temperature_axes.set_xlabel("Position, x [m]")
    temperature_axes.set_ylabel("Temperature, T [°C]")
    
    # Plot the temperature distribution
    temperature_axes.plot(position, temperature_array)


    return temperature_figure


# * CLASSES *
# ? ================================================================ ?

class TemperatureSolver:
    """
    Solves the one-dimensional heat conduction equation for a given domain and boundary conditions.
    
    Attributes:
        length (float) ➜ The length of the one-dimensional domain in meters.
        thermal_conductivity (float) ➜ The thermal conductivity of the material in Watts per meter-Kelvin.
        heat_generation (float) ➜ The volumetric heat generation rate in Watts per cubic meter.
        boundary_left (float) ➜ The temperature at the left boundary in Degrees Celsius.
        boundary_right (float) ➜ The temperature at the right boundary in Degrees Celsius.
    """
    
    def __init__(self, length: float, thermal_conductivity: float, heat_generation: float, boundary_left: float, boundary_right: float) -> None:
        """
        Initializes a new instance of the TemperatureSolver class.
        
        Args:
            length (float) ➜ The length of the one-dimensional domain in meters.
            thermal_conductivity (float) ➜ The thermal conductivity of the material in Watts per meter-Kelvin.
            heat_generation (float) ➜ The volumetric heat generation rate in Watts per cubic meter.
            boundary_left (float) ➜ The temperature at the left boundary in Degrees Celsius.
            boundary_right (float) ➜ The temperature at the right boundary in Degrees Celsius.
        """
        self.length = length
        self.thermal_conductivity = thermal_conductivity
        self.heat_generation = heat_generation
        self.boundary_left = boundary_left
        self.boundary_right = boundary_right
        
        self.position = np.linspace(0, length, 100)

        
    def temperature_solver(self) -> np.ndarray:
        """
        Solves for a single temperature value given a value between 0 and LENGTH.
 
        Returns:
            temperature (np.ndarray) ➜ The computed temperature distribution along the one-dimensional domain.
        """
        # ! EQUATION 2 FROM METHODS HANDOUT
        temperature = self.boundary_left + (((self.length**2 / 2) * (self.heat_generation / self.thermal_conductivity)) + (self.boundary_right - self.boundary_left)) * (self.position / self.length) - ((self.length**2 / 2) * (self.heat_generation / self.thermal_conductivity) * ((self.position / self.length)**2))
    
    
        return temperature



# * MAIN *
# ? ================================================================ ?

def main():
    """
    Computes and plots the temperature distribution for a one-dimensional domain with specified thermal properties and boundary conditions.
    """
    temperature_solver = TemperatureSolver(LENGTH, THERMAL_CONDUCTIVITY, HEAT_GENERATION, BOUNDARY_LEFT, BOUNDARY_RIGHT)
    temperature_distribution = temperature_solver.temperature_solver()
    
    temperature_figure = plot_temperature_distribution(temperature_solver.position, temperature_distribution)
    
    # Create dictionary to store results
    figure_dictionary = os.path.join(os.path.dirname(__file__), '..', 'output')
    os.makedirs(figure_dictionary, exist_ok=True)
    
    # Save figure as PDF
    figure_file_path = os.path.join(figure_dictionary, "temperature_distribution.pdf")
    temperature_figure.savefig(figure_file_path)
    
    # Success message
    print(f"✅ Temperature distribution figure saved successfully at: {figure_file_path}")

        
        
# * EXECUTE *
# ? ================================================================ ?
if __name__ == "__main__":
    main()