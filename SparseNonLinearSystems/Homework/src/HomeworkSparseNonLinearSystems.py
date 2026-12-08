# --- coding: utf-8 -*-
"""
TITLE = Initial Value Problem
DATE  = 2026.12.09
_____________________________________________________________________
DESCRIPTION:
Select a method from the "Initial-Value Problems" topic document on Canvas
and use this method to approximate solutions to the Lorenz equations, 
producing results similar to those shown in the document.
_____________________________________________________________________
DISCLAIMER:
- Portions of this code were developed with AI autocomplete tools.
- These tools were used to improve coding efficiency and syntax accuracy.
_____________________________________________________________________
AUTHOR: KanpekiKiseki
"""

# * IMPORTS *
# ? ================================================================ ?

# ! PYTHON TEMPLATES & LIBRARIES !
import matplotlib.pyplot as plt
import numpy as np
import os


# * VARIABLES *
# ? ================================================================ ?
SIGMA = 10
RHO = 28
BETA = 8/3

INITIAL_X = 5.0
INITIAL_Y = 5.0
INITIAL_Z = 5.0

INITIAL_TIME = 0.0
FINAL_TIME = 10.0
TIME_STEP = 0.001


# * FUNCTION *
# ? ================================================================ ?

def plot_lorenz_solutions(time_array: np.ndarray, solution_array: np.ndarray) -> plt.Figure:
    """
    Plots the approximate solutions of the Lorenz equations over time.
    
    Args:
        time_array (np.ndarray): A 1D array of time points.
        solution_array (np.ndarray): Array containing the approximate solutions for each time step.
    
    Returns:
        solutions_figure (plt.Figure): The figure object containing the plotted solutions.
    """
    solutions_figure, solutions_axes = plt.subplots(3, 1, sharex=True)
    
    solutions_axes[0].set_ylabel("x [-]")
    solutions_axes[1].set_ylabel("y [-]")
    solutions_axes[2].set_ylabel("z [-]")
    solutions_axes[2].set_xlabel("Time, t [s]")
    
    # * Plot x-component, y-component, and z-component over time
    solutions_axes[0].plot(time_array, solution_array[:, 0])
    solutions_axes[1].plot(time_array, solution_array[:, 1])
    solutions_axes[2].plot(time_array, solution_array[:, 2])
    
    solutions_figure.tight_layout()
    
    
    return solutions_figure


def plot_attractor_structure(solution_array: np.ndarray) -> plt.Figure:
    """
    Plot 3D strange attractor structure for the approximate solutions of the Lorenz equations.
    
    Args:
        solution_array (np.ndarray): Array containing the approximate solutions for each time step.
    
    Returns:
        attractor_figure (plt.Figure): The figure object containing the 3D attractor plot.
    """
    attractor_figure = plt.figure()
    attractor_axes = attractor_figure.add_subplot(111, projection='3d')

    attractor_axes.set_xlabel("x [-]")
    attractor_axes.set_ylabel("y [-]")
    attractor_axes.set_zlabel("z [-]")

    # * Plot the 3D trajectory of the Lorenz attractor over time
    attractor_axes.plot(solution_array[:, 0], solution_array[:, 1], solution_array[:, 2])
    
    attractor_figure.tight_layout()
    
    
    return attractor_figure


def lorenz_equations(state_vector: np.ndarray) -> np.ndarray:
    """
    Computes the derivatives of the Lorenz system for a given state vector.
    
    Args:
        state_vector (np.ndarray): A 3-element array representing the current state [x, y, z].
    
    Returns:
        derivative_vector (np.ndarray): A 3-element array representing the derivatives [dx/dt, dy/dt, dz/dt].

    """
    state_x, state_y, state_z = state_vector
    
    # ! EQUATION 8 FROM HOMEWORK HANDOUT !
    derivative_x = SIGMA * (state_y - state_x)
    
    # ! EQUATION 9 FROM HOMEWORK HANDOUT !
    derivative_y = state_x * (RHO - state_z) - state_y
    
    # ! EQUATION 10 FROM HOMEWORK HANDOUT !
    derivative_z = state_x * state_y - BETA * state_z
    
    derivative_vector = np.array([derivative_x, derivative_y, derivative_z])
    
    
    return derivative_vector


def explicit_euler(initial_state: np.ndarray, time_array: np.ndarray) -> np.ndarray:
    """
    Solves the Lorenz system using the explicit Euler method.
    
    Args:
        initial_state (np.ndarray): A 3-element array representing the initial state [x0, y0, z0].
        time_array (np.ndarray): A 1D array of time points at which to compute the solution.
    
    Returns:
        solution_array (np.ndarray): Array containing the approximate solutions for each time step.
    """
    solution_array = np.zeros((len(time_array), len(initial_state)))
    
    # ! EQUATION 2 FROM TOPIC HANDOUT !
    solution_array[0] = initial_state
    
    for time_index in range(len(time_array) - 1):
        
        # ! EQUATION 4 FROM TOPIC HANDOUT !
        time_step = time_array[time_index + 1] - time_array[time_index]
        
        current_state = solution_array[time_index]
        
        # * Evaluate Lorenz Equations *
        derivative_vector = lorenz_equations(current_state)
        
        # ! EQUATION 7 FROM TOPIC HANDOUT !
        update_state = derivative_vector * time_step
        
        # ! EQUATION 3 FROM TOPIC HANDOUT !
        next_state = current_state + update_state
        
        solution_array[time_index + 1] = next_state
    
    
    return solution_array


# * MAIN *
# ? ================================================================ ?

def main():
    """
    Approximate the solutions of the Lorenz equations using Explicit Euler's method.
    Generate time solutions and attractor figures.
    """
    initial_state = np.array([INITIAL_X, INITIAL_Y, INITIAL_Z])
    
    steps = round((FINAL_TIME - INITIAL_TIME) / TIME_STEP)
    time_array = np.linspace(INITIAL_TIME, FINAL_TIME, steps + 1)
    
    # ? Solve Lorenz Equations using Explicit Euler ?
    solution_array = explicit_euler(initial_state, time_array)
    
    # ? Plot Lorenz Solutions ?
    lorenz_figure = plot_lorenz_solutions(time_array, solution_array)
    
    # ? Plot Attractor Structure ?
    attractor_figure = plot_attractor_structure(solution_array)
    
    # ? Save Figures ?
    figure_directory = os.path.join(os.path.dirname(__file__), '..', 'output')
    os.makedirs(figure_directory, exist_ok=True)
    
    solutions_path = os.path.join(figure_directory, 'lorenz_solution.pdf')
    lorenz_figure.savefig(solutions_path)
    
    attractor_path = os.path.join(figure_directory, 'attractor_structure.pdf')
    attractor_figure.savefig(attractor_path)


                
# * EXECUTE *
# ? ================================================================ ?
if __name__ == "__main__":
    main()