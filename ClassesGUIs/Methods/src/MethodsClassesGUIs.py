# --- coding: utf-8 -*-
"""
TITLE = Wall Conduction, Plate Conduction, Mixed Vortex using Classes
DATE  = 2026.10.12
_____________________________________________________________________
DESCRIPTION:
Revisit the 1D heat conduction problem from the previous module. Update your code to use a class for strong problem parameters.
Revisit the 2D heat conduction problem from the previous module. Update your code to use a class for strong problem parameters.
Revisit the vortex field problem from the previous module. Update your code to use a class for strong problem parameters.
Modify your classes so that they implement the __call__(self, ...): method, making them callable like functions.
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

# * CONSTANTS *
# ? ================================================================ ?
LENGTH_1D = 1.0                     # Meters [m]
THERMAL_CONDUCTIVITY = 100.0        # Watts per meter-Kelvin [W/(m·K)]
HEAT_GENERATION = 30000.0           # Watts per cubic meter [W/m³]
BOUNDARY_LEFT = 0.0                 # Degrees Celsius [°C]
BOUNDARY_RIGHT = 50.0               # Degrees Celsius [°C]

LENGTH_2D = 1.0                     # Meters [m]
SOURCE = 100.0                      # Heat Source [C/m^2]
SERIES_TERMS = 100                  # Number of terms in the series solution
RADIUS = 2.0                        # Meters [m]
VELOCITY = 1.0                      # Meters per second [m/s]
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
 

def plot_temperature_distribution1D(position: np.ndarray, temperature_array: np.ndarray) -> plt.figure:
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


def plot_temperature_distribution2D(temperature_array : np.ndarray) -> plt.figure:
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
    temperature_axes.set_xticks(np.arange(-LENGTH_2D, LENGTH_2D + 0.5, 0.5))
    temperature_axes.set_yticks(np.arange(-LENGTH_2D, LENGTH_2D + 0.5, 0.5))
    
    # Position arrays
    position_x = np.linspace(-LENGTH_2D, LENGTH_2D, temperature_array.shape[0])
    position_y = np.linspace(-LENGTH_2D, LENGTH_2D, temperature_array.shape[1])
    
    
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


# * CLASSES *
# ? ================================================================ ?

class TemperatureSolver1D:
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
        Initializes a new instance of the TemperatureSolver1D class.
        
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
        
        
    def __call__(self) -> np.ndarray:
        """
        Allows the instance to be called as a function to compute the temperature distribution.

        Returns:
            temperature (np.ndarray) ➜ The computed temperature distribution along the one-dimensional domain.
        """
        return self.temperature_solver()

        
    def temperature_solver(self) -> np.ndarray:
        """
        Solves for a single temperature value given a value between 0 and LENGTH.
 
        Returns:
            temperature (np.ndarray) ➜ The computed temperature distribution along the one-dimensional domain.
        """
        # ! EQUATION 2 FROM METHODS HANDOUT
        temperature = self.boundary_left + (((self.length**2 / 2) * (self.heat_generation / self.thermal_conductivity)) + (self.boundary_right - self.boundary_left)) * (self.position / self.length) - ((self.length**2 / 2) * (self.heat_generation / self.thermal_conductivity) * ((self.position / self.length)**2))
    
    
        return temperature


class TemperatureSolver2D:
    """
    Solves the two-dimensional heat conduction equation for a given domain and boundary conditions.
    
    Attributes:
        source (float) ➜ The heat source term in the two-dimensional domain.
        length (float) ➜ The length of the domain in meters.
        series_terms (int) ➜ The number of terms to use in the series expansion for the temperature correction.
    """
    
    def __init__(self, source: float, length: float, series_terms: int) -> None:
        """
        Initializes a new instance of the TemperatureSolver2D class.
        
        Args:
            source (float) ➜ The heat source term in the two-dimensional domain.
            length (float) ➜ The length of the domain in meters.
            series_terms (int) ➜ The number of terms to use in the series expansion for the temperature correction.
        """
        self.source = source
        self.length = length
        self.series_terms = series_terms
      
        
    def __call__(self, position_x: float, position_y: float) -> float:
        """
        Solves for the temperature at the specified coordinates by calling the temperature_solver method.

        Args:
            position_x (float) ➜ The x-coordinate in the domain.
            position_y (float) ➜ The y-coordinate in the domain.

        Returns:
            temperature (float) ➜ The computed temperature at the specified coordinates.
        """
        
        return self.temperature_solver(position_x, position_y)
        
        
    def temperature_solver(self, position_x: float, position_y: float) -> float:
        """
        Solve the temperature distribution over a two-dimensional domain.
        
        Args:
            position_x (float) ➜ The x-coordinate in the domain.
            position_y (float) ➜ The y-coordinate in the domain.
        
        Returns:
            temperature (float) ➜ The computed temperature at the specified coordinates.
        """
        # ! EQUATION 5 FROM PROJECT HANDOUT !
        base_temperature = (self.source * self.length**2) / 2 * (1 - (position_x/self.length)**2)
        
        # Initialize the temperature correction term
        temperature_correction = 0.0
        
        for index in range(self.series_terms):
            
            # ! EQUATION 7 FROM PROJECT HANDOUT !
            eigenvalue = (2 * index + 1) / (2 * self.length) * np.pi
            
            # ! EQUATION 6 FROM PROJECT HANDOUT !
            temperature_correction += -2 * self.source * self.length**2 * (-1)**index / (eigenvalue * self.length)**3 * np.cosh(eigenvalue * position_y) / np.cosh(eigenvalue * self.length) * np.cos(eigenvalue * position_x)
        
        # ! EQUATION 4 FROM PROJECT HANDOUT !
        temperature = base_temperature + temperature_correction
        
        
        return temperature


class VectorSolver:
    """
    Solves for the velocity vector in a circular domain based on the tangential velocity and angular position.
    
    Attributes:
        radius (float) ➜ The radius of the circular domain.
        velocity (float) ➜ The tangential velocity at the boundary of the circular domain.
    """
    
    def __init__(self, radius: float, velocity: float) -> None:
        """
        Initializes a new instance of the VectorSolver class.
        
        Args:
            radius (float) ➜ The radius of the circular domain.
            velocity (float) ➜ The tangential velocity at the boundary of the circular domain.
        """
        self.radius = radius
        self.velocity = velocity
        

    def __call__(self, position_x: float, position_y: float) -> np.ndarray:
        """
        Solves for the velocity vector at the given positions using vectorized computation.

        Args:
            position_x (float or np.ndarray) ➜ The x-coordinate(s) in the domain.
            position_y (float or np.ndarray) ➜ The y-coordinate(s) in the domain.

        Returns:
            velocity_vectors (np.ndarray) ➜ The velocity vectors at the given positions.
        """
        
        vectorized_solver = np.vectorize(self.vector_solver, signature='(),()->(component)')
        
        
        return vectorized_solver(position_x, position_y)
        
    
    def vector_solver(self, position_x: float, position_y: float) -> np.ndarray:
        """
        Solves for the velocity vector at the given position based on the tangential velocity and angular position.
        
        Args:
            position_x (float) ➜ The x-coordinate in the domain.
            position_y (float) ➜ The y-coordinate in the domain.
         
        Returns:
            velocity_vector (np.ndarray) ➜ The velocity vector at the given position.
        """
        # Compute radial position
        radial_position = np.sqrt(position_x**2 + position_y**2)
        
        # Compute angular position
        angular_position = np.arctan2(position_y, position_x)
        
        # ! EQUATION 3 FROM PROJECT HANDOUT !
        if radial_position <= self.radius:
            tangential_velocity = radial_position * self.velocity / self.radius
        
        else:
            tangential_velocity = 1 / radial_position * (self.radius * self.velocity)
            
        # ! EQUATION 8 FROM PROJECT HANDOUT !
        velocity_vector = np.array([-tangential_velocity * np.sin(angular_position), tangential_velocity * np.cos(angular_position)])
        
        
        return velocity_vector



    
# * MAIN *
# ? ================================================================ ?

def main():
    """
    Computes and plots the temperature distribution for a one-dimensional domain with specified thermal properties and boundary conditions.
    """
    # ? Solve 1D temperature distribution ?
    temperature1D_solver = TemperatureSolver1D(LENGTH_1D, THERMAL_CONDUCTIVITY, HEAT_GENERATION, BOUNDARY_LEFT, BOUNDARY_RIGHT)
    temperature1D_distribution = temperature1D_solver()
    
    temperature1D_figure = plot_temperature_distribution1D(temperature1D_solver.position, temperature1D_distribution)
    
    # ? Solve 2D temperature distribution ?
    temperature2D_solver = TemperatureSolver2D(SOURCE, LENGTH_2D, SERIES_TERMS)

    temperature_x = np.linspace(-LENGTH_2D, LENGTH_2D, 100)
    temperature_y = np.linspace(-LENGTH_2D, LENGTH_2D, 100)
    temperature_position_x, temperature_position_y = np.meshgrid(temperature_x, temperature_y)
    
    temperature2D_distribution = temperature2D_solver(temperature_position_x, temperature_position_y)
    temperature2D_figure = plot_temperature_distribution2D(temperature2D_distribution)
    
    # ? Solve vector field ?
    vector_solver = VectorSolver(RADIUS, VELOCITY)

    vector_x = np.linspace(-RADIUS, RADIUS, 20)
    vector_y = np.linspace(-RADIUS, RADIUS, 20)
    vector_position_x, vector_position_y = np.meshgrid(vector_x, vector_y)
    
    vector_distribution = vector_solver(vector_position_x, vector_position_y)
    vector_figure = plot_vector_field(vector_distribution)
    
    # Create dictionary to store results
    figure_dictionary = os.path.join(os.path.dirname(__file__), '..', 'output')
    os.makedirs(figure_dictionary, exist_ok=True)
    
    # Save figure as PDFs
    figure_file_path_1D = os.path.join(figure_dictionary, "temperature_distribution_1D.pdf")
    temperature1D_figure.savefig(figure_file_path_1D)
    
    figure_file_path_2D = os.path.join(figure_dictionary, "temperature_distribution_2D.pdf")
    temperature2D_figure.savefig(figure_file_path_2D)

    figure_file_path_vector = os.path.join(figure_dictionary, "vector_field.pdf")
    vector_figure.savefig(figure_file_path_vector)
    
    # Success message
    print(f"✅ Temperature 1D distribution figure saved successfully at: {figure_file_path_1D}")
    print(f"✅ Temperature 2D distribution figure saved successfully at: {figure_file_path_2D}")
    print(f"✅ Vector field figure saved successfully at: {figure_file_path_vector}")

        
        
# * EXECUTE *
# ? ================================================================ ?
if __name__ == "__main__":
    main()