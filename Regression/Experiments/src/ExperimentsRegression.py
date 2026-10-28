# --- coding: utf-8 -*-
"""
TITLE = Savtisky-Golay Smoother & Savtisky-Golay Differentiation
DATE  = 2026.10.28
_____________________________________________________________________
DESCRIPTION:
Write a code which applies Savitsky-Golay filtering to smooth temperature versus time data for water in a phase-change coffee cup.
Write a code which applies Savitsky-Golay filtering to compute smooth derivative approximations to transient temperature data from brass cylinder cooled by wind tunnel flow.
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
import argparse as ap
import numpy as np
import scipy as sp
import os

from scipy.signal import savgol_filter
from datetime import datetime


# * CONSTANTS *
# ? ================================================================ ?
WINDOW_SIZE = 301
POLYNOMIAL_DEGREE = 3

MILLIMETERS_METERS = 10**3

THERMAL_CONDUCTIVITY = 3.003 * 10**(-2)
SPECIFIC_HEAT = 3.471 * 10**6
THERMO_DIAMETER = 1.14 / MILLIMETERS_METERS
AIR_DIAMETER = 3.97 / MILLIMETERS_METERS

# * FUNCTION *
# ? ================================================================ ?

def process_data(file_path: str, file_name: str) -> str:
    """
    Process data to apply Savitsky-Golay filtering
    
    Args:
        file_path (str): path to raw data
        file_name (str): name for processed file
        
    Returns:
        processed_file_path (str): path to processed file
    """
    data = []
    
    with open(file_path, 'r') as file:
        
        for line in file:
            line = line.strip()
            
            if not line or line.startswith('#'):
                continue
            
            data.append(line)
    
    processed_data = [line.split() for line in data]
    processed_directory = os.path.join(os.path.dirname(__file__), '..', 'data/processed')
    os.makedirs(processed_directory, exist_ok=True)
    
    processed_file_path = os.path.join(processed_directory, file_name + ".txt")
    
    with open(processed_file_path, 'w', encoding='utf-8') as processed_file:
        for line in processed_data:
            processed_file.write("\t".join(line) + "\n")
    
    
    return processed_file_path


def process_phase_change_data(file_path: str) -> tuple[np.ndarray, np.ndarray]:
    """
    Load phase-change timestamps and temperatures
    
    Args:
        file_path (str): path to the data file
    
    Returns:
        elapsed_time (np.ndarray): phase-change timestamps
        temperatures (np.ndarray): corresponding temperatures
    """
    timestamps = []
    temperatures = []
    
    with open(file_path, 'r', encoding='utf-8') as file:
        for line in file:
            line = line.strip()
            
            if not line or line.startswith('#'):
                continue
            
            columns = line.split()
            
            timestamp = datetime.strptime(f"{columns[0]} {columns[1]}", "%Y-%m-%d %H:%M:%S.%f")
            
            timestamps.append(timestamp)
            temperatures.append(float(columns[3]) - 273.15)
    
    elapsed_time = np.array([(time - timestamps[0]).total_seconds() for time in timestamps])
    
    temperature = np.array(temperatures)
    
    return elapsed_time, temperature
  

def setup_figure() -> tuple[plt.Figure, plt.Axes]:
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


def savitsky_golay(independent_variable: np.ndarray, dependent_variable: np.ndarray, window_size: int, polynomial_degree: int, derivative_order: int = 0) -> np.ndarray:
    """
    Apply Savitsky-Golay smoothing or differentiation using local polynomial regression. 
    
    Args:
        independent_variable (np.ndarray): independent variable values
        dependent_variable (np.ndarray): dependent variable values
        window_size (int): size of the smoothing window
        polynomial_degree (int): degree of the polynomial
        derivative_order (int): order of derivative (default 0)
    
    Returns:
        filtered_values (np.ndarray): Smoothed measurements or derivative evaluated at each independent point.
    """
    independent_variable = np.asarray(independent_variable, dtype=float)
    dependent_variable = np.asarray(dependent_variable, dtype=float)
    neighbors = window_size // 2
    filtered_values = np.zeros_like(dependent_variable, dtype=float)
    
    for index in range(independent_variable.size):
        window_start = max(0, min(index - neighbors, independent_variable.size - window_size))
        window_end = window_start + window_size
        
        # ! EQUATION 3 FROM HANDOUT !
        local_position = independent_variable[window_start:window_end] - independent_variable[index]
        local_values = dependent_variable[window_start:window_end] - dependent_variable[index]
        
        polynomial_coefficients = np.polyfit(local_position, local_values, polynomial_degree)
        
        if derivative_order == 0:
            # ! EQUATION 4 FROM HANDOUT !
            filtered_values[index] = np.polyval(polynomial_coefficients, 0.0) + dependent_variable[index]
        
        else:
            # ! EQUATION 5 FROM HANDOUT !
            derivative_coefficients = np.polyder(polynomial_coefficients, m=derivative_order)
            filtered_values[index] = np.polyval(derivative_coefficients, 0.0)
    
    
    return filtered_values


def compute_temperature_correction(temperature_derivative: np.ndarray) -> np.ndarray:
    """
    Comute the cylinder temperature correction using the FDM Experiments Module.
    
    Args:
        temperature_derivative (np.ndarray): Junction temperature derivative
    
    
    Returns:
        temperature_correction (np.ndarray): Cylinder temperature correction
    """
    # ! EQUATION 1 FROM FDM Handout !
    correction_factor = (SPECIFIC_HEAT / (2 * THERMAL_CONDUCTIVITY)) * (THERMO_DIAMETER / 2)**2 * np.log(AIR_DIAMETER / THERMO_DIAMETER)
    
    temperature_correction = correction_factor * temperature_derivative
    
    
    return temperature_correction


def plot_cylinder_figure(finite_difference_time: np.ndarray, finite_difference_correction: np.ndarray, filtered_time: np.ndarray, filtered_correction) -> plt.Figure:
    """
    Plot the cylinder temperature correction computed using finite differences and Savitzky-Golay filtering (SGF).
    
    Args:
        finite_difference_time (np.ndarray): Time for FDM
        finite_difference_correction (np.ndarray): FDM correction
        filtered_time (np.ndarray): Time for filtered
        filtered_correction (np.ndarray): Filtered correction
    
    Returns:
        cylinder_figure (plt.Figure): Figure containing the derivative comparison.
    """
    cylinder_figure, cylinder_axes = setup_figure()
    
    cylinder_axes.set_xlabel(r"Time, $t$ [s]")
    cylinder_axes.set_ylabel(r"Temperature, $T$ [C]")
    
    cylinder_axes.plot(finite_difference_time, finite_difference_correction, label="FDM", marker="+", color="orange", linestyle="None")
    cylinder_axes.plot(filtered_time, filtered_correction, label="SGF", color="blue", linestyle="-")
    
    cylinder_axes.legend()
    cylinder_figure.tight_layout()
    
    
    return cylinder_figure


def plot_phase_change_figure(time: np.ndarray, temperature: np.ndarray, filtered_temperature: np.ndarray) -> plt.Figure:
    """
    Plot smoothed temperature data collected from a phase change coffee cup and measured by a thermistor.
    
    Args:
        time (np.ndarray): Elapsed time in seconds
        temperature (np.ndarray): Measured temperature
        filtered_temperature (np.ndarray): Smoothed temperature
    
    Returns:
        phase_figure (plt.Figure): Figure containing the measured filtered temperature plot.
    """
    phase_figure, phase_axes = setup_figure()
    
    phase_axes.set_xlabel(r"Time, $t$ [min]")
    phase_axes.set_ylabel(r"Temperature, $T$ [C]")
    
    phase_axes.plot(time / 60, temperature, label="Data", color="orange", linestyle=":")
    phase_axes.plot(time / 60, filtered_temperature, label="Filtered", color="blue", linestyle="-", linewidth=0.8, alpha=0.7)
    
    phase_axes.legend()
    phase_figure.tight_layout()
   
    
    return phase_figure 


# * MAIN *
# ? ================================================================ ?

def main():
    """
    Process cylinder and phase change data files.
    """
    parser = ap.ArgumentParser(description="Process Data Files")
    parser.add_argument("-c", "--Cylinder_data", type=str, help="Path to cylinder data files")
    parser.add_argument("-pc", "--Phase_change_data", type=str, help="Path to phase change data files")

    # ! python "(file_path)ExperimentsRegression.py" -c "(file_path)Cylinder.txt" -pc  "(file_path)PhaseChange.txt" 
    args = parser.parse_args()
    
    if not any([args.Cylinder_data, args.Phase_change_data]):
        parser.error("Provide at least one input file, -c or -pc.")
    
    try:
        if args.Cylinder_data:
            cylinder_file = process_data(args.Cylinder_data, "cylinder")
            cylinder_data = np.loadtxt(cylinder_file)
        
        if args.Phase_change_data:
            phase_change_file = process_data(args.Phase_change_data, "phase")
            phase_time, phase_temperature = process_phase_change_data(phase_change_file)
        
    except Exception as e:
        print(f"Error: {e}")
        
    if args.Cylinder_data:
        cylinder_time = cylinder_data[:,0]
        cylinder_temperature = cylinder_data[:,1]
        
        # ! EQUATION 2 FROM FDM HANDOUT !
        cylinder_finite_difference = np.diff(cylinder_temperature) / np.diff(cylinder_time)
        
        cylinder_finite_difference_time = cylinder_time[:-1]
        
        cylinder_filtered_derivative = savitsky_golay(cylinder_time, cylinder_temperature, WINDOW_SIZE, POLYNOMIAL_DEGREE, derivative_order=1)
        
        cylinder_fdm_correction = compute_temperature_correction(cylinder_finite_difference)
        cylinder_sgf_correction = compute_temperature_correction(cylinder_filtered_derivative)
        
        cylinder_figure = plot_cylinder_figure(cylinder_finite_difference_time, cylinder_fdm_correction, cylinder_time, cylinder_sgf_correction)
        
    if args.Phase_change_data:
        phase_smoothed = savitsky_golay(phase_time, phase_temperature, WINDOW_SIZE, POLYNOMIAL_DEGREE, derivative_order=0)
        
        phase_figure = plot_phase_change_figure(phase_time, phase_temperature, phase_smoothed)
            
    figure_dictionary = os.path.join(os.path.dirname(__file__), '..', 'output')
    os.makedirs(figure_dictionary, exist_ok=True)
    
    if args.Cylinder_data:
        cylinder_file_path = os.path.join(figure_dictionary, "cylinder.pdf")
        cylinder_figure.savefig(cylinder_file_path)
        
    if args.Phase_change_data:
        phase_file_path = os.path.join(figure_dictionary, "phase.pdf")
        phase_figure.savefig(phase_file_path)
        

# * EXECUTE *
# ? ================================================================ ?
if __name__ == "__main__":
    main()