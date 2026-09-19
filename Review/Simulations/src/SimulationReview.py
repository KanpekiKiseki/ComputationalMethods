# --- coding: utf-8 -*-
"""
TITLE = Two-Dimensional Heat Transfer & Vortex Field
DATE  = 2026.01.01
_____________________________________________________________________
DESCRIPTION:
Plot the solution to the two-dimensional heat conduction over an assumed domain.
Plot the vector field described by EQUATION 2 & EQUATION 3.
Plot the sharp-to-smooth transition in the field.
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

# * VARIABLES *
# ? ================================================================ ?

# Two-Dimensional Heat Transfer 
LENGTH = 1.0                        # Meters [m]
SOURCE = 100.0                      # Heat Source [C/m^2]
SERIES_TERMS = 100                  # Number of terms in a

# Vortex Flow Field
RADIUS = 2.0                        # Meters [m]
VELOCITY = 1.0                      # Meters per second [m/s]

# Sharp-to-Smooth Transition
TRANSITION_START = 0.6 * RADIUS     # Meters [m]
TRANSITION_END = 1.5 * RADIUS       # Meters [m]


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
    Plot the temperature distribution over a two-dimensional domain.
    
    Args:
        temperature_array (np.ndarray) ➜ A two-dimensional array representing the temperature distribution.
    
    Returns:
        temperature_figure (plt.figure) ➜ A Matplotlib figure object containing the temperature distribution plot.
    """
    # Setup figure and axes
    temperature_figure, temperature_axes = setup_figure()
    
    # Axes labels
    temperature_axes.set_xlabel("Position, x [m]")
    temperature_axes.set_ylabel("Position, y [m]")
    temperature_axes.set_xticks(np.arange(-LENGTH, LENGTH + 0.5, 0.5))
    temperature_axes.set_yticks(np.arange(-LENGTH, LENGTH + 0.5, 0.5))
    
    # Position arrays
    position_x = np.linspace(-LENGTH, LENGTH, temperature_array.shape[0])
    position_y = np.linspace(-LENGTH, LENGTH, temperature_array.shape[1])
    
    
    # Plot temperature distribution
    contour_filled = temperature_axes.contourf(position_x, position_y, temperature_array, levels=15, antialiased=False)
    contour_filled.set_rasterized(True)
    
    # Add colorbar
    temperature_figure.colorbar(contour_filled, ax=temperature_axes, label="Temperature, T [C]")
    
    
    return temperature_figure


def plot_vector_field(vector_field : np.ndarray) -> plt.figure:
    """
    Plot the vector field over a two-dimensional domain.
    
    Args:
        vector_field (np.ndarray) ➜ A two-dimensional array representing the vector field.
    
    Returns:
        vortex_figure (plt.figure) ➜ A Matplotlib figure object containing the vector field plot.
    """
    # Setup figure and axes
    vortex_figure, vortex_axes = setup_figure()
    
    # Axes labels
    vortex_axes.set_xlabel("Position, x [m]")
    vortex_axes.set_ylabel("Position, y [m]")
    vortex_axes.set_xticks(np.arange(-RADIUS, RADIUS + 2, 2))
    vortex_axes.set_yticks(np.arange(-RADIUS, RADIUS + 2, 2))
    
    # Position arrays
    position_x = np.linspace(-RADIUS, RADIUS, vector_field.shape[0])
    position_y = np.linspace(-RADIUS, RADIUS, vector_field.shape[1])
    
    # Coordinate grids for quiver plot
    coordinate_x, coordinate_y = np.meshgrid(position_x, position_y)
    
    # Extract vector components
    vector_u = vector_field[:, :, 0]
    vector_v = vector_field[:, :, 1]
    
    # Compute the magnitude of the vector field
    vector_magnitude = np.sqrt(vector_u**2 + vector_v**2)
    
    # Plot vortex field
    vector_field = vortex_axes.quiver(coordinate_x, coordinate_y, vector_u, vector_v, vector_magnitude, headwidth=4, headlength=6, headaxislength=6, width=0.005)

    # Add colorbar
    vortex_figure.colorbar(vector_field, ax=vortex_axes, label="Velocity, V [m/s]")
    
    
    return vortex_figure


def plot_sharp_smooth_transition(radial_position : np.ndarray, transition_array : np.ndarray) -> plt.figure:
    """
    Plot the sharp-to-smooth transition in the field.
    
    Args:
        radial_position (np.ndarray) ➜ The radial positions in the domain.
        transition_array (np.ndarray) ➜ The array containing the sharp-to-smooth transition values.
    
    
    Returns:
        transition_figure (plt.figure) ➜ A Matplotlib figure object containing the sharp-to-smooth transition plot.
    """
    # Setup figure and axes
    transition_figure, transition_axes = setup_figure()

    # Axes labels
    transition_axes.set_xlabel("Position, r [m]")
    transition_axes.set_ylabel("Velocity, V [m/s]")
    
    # Plot sharp transition
    transition_axes.plot(radial_position, transition_array[:, 0], label="Sharp")
    
    # Plot smooth transition
    transition_axes.plot(radial_position, transition_array[:, 1], linestyle="--", label="Smooth")
    
    # Legend
    transition_axes.legend()



    return transition_figure

@np.vectorize(signature='(),()->()')
def temperature_solver(position_x : float, position_y : float) -> float:
    """
    Solve the temperature distribution over a two-dimensional domain.
    
    Args:
        position_x (float) ➜ The x-coordinate in the domain.
        position_y (float) ➜ The y-coordinate in the domain.
    
    Returns:
        temperature (float) ➜ The temperature at the given position.
    
    Raises:
    """
    # ! EQUATION 5 FROM PROJECT HANDOUT !
    base_temperature = (SOURCE * LENGTH**2) / 2 * (1 - (position_x/LENGTH)**2)
    
    # Initialize the temperature correction term
    temperature_correction = 0.0
    
    for index in range(SERIES_TERMS):
        
        # ! EQUATION 7 FROM PROJECT HANDOUT !
        eigenvalue = (2 * index + 1) / (2 * LENGTH) * np.pi
        
        # ! EQUATION 6 FROM PROJECT HANDOUT !
        temperature_correction += -2 * SOURCE * LENGTH**2 * (-1)**index / (eigenvalue * LENGTH)**3 * np.cosh(eigenvalue * position_y) / np.cosh(eigenvalue * LENGTH) * np.cos(eigenvalue * position_x)
    
    # ! EQUATION 4 FROM PROJECT HANDOUT !
    temperature = base_temperature + temperature_correction
    
    
    return temperature

@np.vectorize(signature='(),()->(components)')
def vector_solver(position_x : float, position_y : float) -> np.ndarray:
    """
    Solve the vector field over a two-dimensional domain.
    
    Args:
        position_x (float) ➜ The x-coordinate in the domain.
        position_y (float) ➜ The y-coordinate in the domain.
    
    Returns:
        velocity_vector (np.ndarray) ➜ The vector field at the given position.
    """
    # Compute radial position
    radial_position = np.sqrt(position_x**2 + position_y**2)
    
    # Compute angular position
    angular_position = np.arctan2(position_y, position_x)
    
    # ! EQUATION 3 FROM PROJECT HANDOUT !
    if radial_position <= RADIUS:
        tangential_velocity = radial_position * VELOCITY / RADIUS
    
    else:
        tangential_velocity = 1 / radial_position * (RADIUS * VELOCITY)
        
    # ! EQUATION 8 FROM PROJECT HANDOUT !
    velocity_vector = np.array([-tangential_velocity * np.sin(angular_position), tangential_velocity * np.cos(angular_position)])
    
    
    return velocity_vector

@np.vectorize(signature='()->(components)')
def sharp_smooth_transition_solver(radial_position : float) -> np.ndarray:
    """
    Solve the sharp-to-smooth transition in the field.
    
    Args:
        radial_position (float) ➜ The radial position in the domain.
    
    Returns:
        transition_velocity (np.ndarray) ➜ The transition velocity at the given radial position.
    """
    # ! EQUATION 3 FROM PROJECT HANDOUT !
    if radial_position <= RADIUS:
        sharp_velocity = radial_position * VELOCITY / RADIUS
    
    else:
        sharp_velocity = 1 / radial_position * (RADIUS * VELOCITY)
    
    # Velocity at transitions boundaries
    start_velocity = TRANSITION_START * VELOCITY / RADIUS
    end_velocity = RADIUS * VELOCITY / TRANSITION_END
    
    # Slope of the transitions boundaries
    start_slope = VELOCITY / RADIUS
    end_slope = -(RADIUS * VELOCITY) / (TRANSITION_END)**2

    # ! EQUATION 9 FROM PROJECT HANDOUT !
    coefficient_matrix = np.array([
        [1, TRANSITION_START, TRANSITION_START**2, TRANSITION_START**3],
        [0, 1, 2 * TRANSITION_START, 3 * TRANSITION_START**2],
        [1, TRANSITION_END, TRANSITION_END**2, TRANSITION_END**3],
        [0, 1, 2 * TRANSITION_END, 3 * TRANSITION_END**2]
    ])
    
    # Boundary vector
    boundary_vector = np.array([
        start_velocity,
        start_slope,
        end_velocity,
        end_slope
    ])

    # Solve for the transition coefficients
    transition_coefficients = np.linalg.solve(coefficient_matrix, boundary_vector)
    
    # Compute smooth velocity
    if radial_position < TRANSITION_START:
        smooth_velocity = sharp_velocity
    
    elif radial_position <= TRANSITION_END:
        
        # ! EQUATION 9 FROM PROJECT HANDOUT !
        smooth_velocity = (transition_coefficients[0] + 
                           transition_coefficients[1] * radial_position + 
                           transition_coefficients[2] * radial_position**2 + 
                           transition_coefficients[3] * radial_position**3
                           )
    
    else:
        smooth_velocity = sharp_velocity
        
    transition_velocity = np.array([sharp_velocity, smooth_velocity])


    return transition_velocity



# * MAIN *
# ? ================================================================ ?

def main():
    """
    Main function to execute the simulation and generate figures for temperature distribution, vector field, and sharp-to-smooth transition.
    """
    # 2D heat transfer
    temperature_x = np.linspace(-LENGTH, LENGTH, 100)
    temperature_y = np.linspace(-LENGTH, LENGTH, 100)
    
    temperature_x, temperature_y = np.meshgrid(temperature_x, temperature_y)
    temperature_array = temperature_solver(temperature_x, temperature_y)
    
    temperature_figure = plot_temperature_distribution(temperature_array)
    
    # Vortex flow field
    vector_x = np.linspace(-RADIUS, RADIUS, 20)
    vector_y = np.linspace(-RADIUS, RADIUS, 20)
    
    vector_x, vector_y = np.meshgrid(vector_x, vector_y)
    vector_array = vector_solver(vector_x, vector_y)
    
    vector_figure = plot_vector_field(vector_array)
    
    # Sharp to smooth transition
    radial_position = np.linspace(0, 2 * RADIUS, 100)
    
    transition_array = sharp_smooth_transition_solver(radial_position)
    
    transition_figure = plot_sharp_smooth_transition(radial_position, transition_array)
    
    
    # ! Store figures
    # Create dictionary to store results
    figure_dictionary = os.path.join(os.path.dirname(__file__), '..', 'output')
    os.makedirs(figure_dictionary, exist_ok=True)
    
    # Save temperature figure as PDF
    figure_file_path = os.path.join(figure_dictionary, "temperature_distribution.pdf")
    temperature_figure.savefig(figure_file_path)
    
    # Save vector field figure as PDF
    figure_file_path = os.path.join(figure_dictionary, "vector_field.pdf")
    vector_figure.savefig(figure_file_path)
    
    # Save sharp-to-smooth transition figure as PDF
    figure_file_path = os.path.join(figure_dictionary, "sharp_smooth_transition.pdf")
    transition_figure.savefig(figure_file_path)
    
    # Success message
    print(f"✅ All figures saved successfully at: {figure_dictionary}")
    
    pass

        
        
# * EXECUTE *
# ? ================================================================ ?
if __name__ == "__main__":
    main()