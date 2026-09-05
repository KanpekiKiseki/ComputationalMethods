# --- coding: utf-8 -*-
"""
TITLE = One-Dimensional Heat Transfer
DATE  = 2026.09.09
_____________________________________________________________________
DESCRIPTION:
Plot the solution to the one-dimensional heat conduction equation over an assumed domain with reasonable property selections.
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
import numpy as np
import matplotlib.pyplot as plt

# ! PROJECT MODULES !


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
 

def plot_temperature_distribution(temperature_array : np.ndarray) -> plt.figure:
    """
    Plots the temperature distribution along the one-dimensional domain.
    
    Args:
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
    temperature_axes.plot(np.linspace(0, LENGTH, len(temperature_array)), temperature_array)


    return temperature_figure


def temperature_solver(position : float) -> float:
    """
    Solves for a single temperature value given a value between 0 and LENGTH.
    
    Args:
        position (float) ➜ A position along the one-dimensional domain (0 to LENGTH).
    
    Returns:
        temperature (float) ➜ The temperature at the given position.
    """
    # ! EQUATION 2 FROM METHODS HANDOUT
    temperature = BOUNDARY_LEFT + (((LENGTH**2 / 2) * (HEAT_GENERATION / THERMAL_CONDUCTIVITY)) + (BOUNDARY_RIGHT - BOUNDARY_LEFT)) * (position / LENGTH) - ((LENGTH**2 / 2) * (HEAT_GENERATION / THERMAL_CONDUCTIVITY) * ((position / LENGTH)**2))
    
    
    return temperature



# * MAIN *
# ? ================================================================ ?

def main():
    """
    Solves the one-dimensional steady-state heat conduction problem with internal heat generation and plots the temperature distribution.
    """
    # Compute the temperature distribution across the domain
    temperature_array = np.array([temperature_solver(x) for x in np.linspace(0, LENGTH, 100)])
    
    # Plot the temperature distribution
    temperature_figure = plot_temperature_distribution(temperature_array)
    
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