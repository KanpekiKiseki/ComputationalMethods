# --- coding: utf-8 -*-
"""
TITLE = Approximate Derivatives
DATE  = 2026.09.25
_____________________________________________________________________
DESCRIPTION:
Compute and plot the temperature correction of the test cylinder from 
the transient cooling experiment using several difference steps.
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
import argparse as ap
import numpy as np
import matplotlib.pyplot as plt

# * VARIABLES *
# ? ================================================================ ?
MILLIMETERS_METERS = 10**3

THERMAL_CONDUCTIVITY = 3.003 * 10**(-2)
SPECIFIC_HEAT = 3.471 * 10**6
THERMO_DIAMETER = 1.14 / MILLIMETERS_METERS
AIR_DIAMETER = 3.97 / MILLIMETERS_METERS

STEP_INFO = {
    "STEP_1":{
        "step": 1,
        "label": "Step=1",
        "marker": "1",
        "color": "blue"
        },
    
    "STEP_2":{
        "step": 2,
        "label": "Step=2",
        "marker": "2",
        "color": "orange"
        },
    
    "STEP_3":{
        "step": 4,
        "label": "Step=4",
        "marker": "3",
        "color": "green"
        },
    
    "STEP_4":{
        "step": 8,
        "label": "Step=8",
        "marker": "4",
        "color": "red"
        }
}

# * FUNCTION *
# ? ================================================================ ?

def process_cylinder_data(file_path : str) -> list[list[float]]:
    """
    Read cylinder data from a specified text file
    Save the processed cylinder to a text file for future reference.
    
    Args:
        file_path (str) ➜ The path to the text file containing the cylinder data.
    
    Returns:
        cylinder_data (list[list[float]]) ➜ The processed cylinder data as a list of lists of floats.
    """
    # Initialize an empty list to store cylinder data
    cylinder_data = []
    
    # Open the file and read its contents except the header lines (#)
    with open(file_path, 'r') as file:
        
        for line in file:
            
            line = line.strip()
            
            if not line or line.startswith("#"):
                continue
            
            cylinder_data.append([float(value) for value in line.split()])
    
    # Store processed cylinder data
    processed_data_directory = os.path.join(os.path.dirname(__file__), '..', 'data/processed')
    os.makedirs(processed_data_directory, exist_ok=True)
    
    # Save the processed cylinder data to a new file
    processed_file_path = os.path.join(processed_data_directory, "Cylinder.txt")
    
    # Save the processed cylinder data to the file
    with open(processed_file_path, 'w', encoding='utf-8') as processed_file:
        for row in cylinder_data:
            processed_file.write(f"{row[0]} {row[1]} {row[2]}\n")
    
    
    return cylinder_data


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


def plot_temperature_correction(temperature_correction_results : dict[int, dict[str, np.ndarray]]) -> plt.figure:
    """
    Plot the temperature correction for different step sizes.
    
    Args:
        temperature_correction_results (dict[int, dict[str, np.ndarray]]) ➜ A dictionary containing temperature correction results for different step sizes. The keys are step sizes, and the values are dictionaries with keys "time" and "temperature_correction" mapping to NumPy arrays.
    
    
    Returns:
        correction_figure (plt.figure) ➜ The figure object containing the temperature correction plot.
    """
    correction_figure, correction_axes = setup_figure()
    
    correction_axes.set_xlabel(r"Time, $t$ [s]")
    correction_axes.set_ylabel(r"Temperature Correction, T[C]")
        
    for step, step_info in STEP_INFO.items():
        if step in temperature_correction_results:
            time = temperature_correction_results[step]["time"]
            temperature_correction = temperature_correction_results[step]["temperature_correction"]
            correction_axes.plot(time, temperature_correction, label=step_info["label"], marker=step_info["marker"], color=step_info["color"], linestyle="None")
    
    correction_axes.legend()
    correction_figure.tight_layout()
    

    return correction_figure


# * CLASSES *
# ? ================================================================ ?
class ApproximateDerivative:
    """
    Class to approximate derivatives and compute temperature corrections for cylinder data.
    
    Attributes:
        time (np.ndarray) ➜ Array of time values from the cylinder data.
        junction_temperature (np.ndarray) ➜ Array of junction temperature values from the cylinder data.
        step_size (float) ➜ The step size used for finite difference approximation.
    """
    
    def __init__(self, cylinder_data : np.ndarray, step_size: float) -> None:
        """
        Initializes a new instance of the ApproximateDerivative class.
        
        Args:
            cylinder_data (np.ndarray) ➜ Array containing the cylinder data with time and junction temperature columns.
            step_size (float) ➜ The step size used for finite difference approximation.
        """
        self.time = cylinder_data[:, 0]
        self.junction_temperature = cylinder_data[:, 1]
        self.step_size = step_size

    
    def compute_junction_temperature(self) -> dict[str, np.ndarray]:
        """
        Compute the derivative of the junction temperature with respect to time using finite differences.

        Returns:
            junction_results (dict[str, np.ndarray]) ➜ A dictionary containing the time array and the corresponding junction temperature derivative.
        """
        step = self.step_size 
        
        current_time = self.time[:-step]
        current_junction_temperature = self.junction_temperature[:-step]
        
        next_time = self.time[step:]
        next_junction_temperature = self.junction_temperature[step:]
        
        # ! EQUATION 2 FROM EXPERIMENTS HANDOUT ! 
        junction_derivative = (next_junction_temperature - current_junction_temperature) / (next_time - current_time)

        junction_results = {
            "time": current_time,
            "junction_derivative": junction_derivative
        }
        
        
        return junction_results


    def compute_temperature_correction(self, junction_derivative: dict[str, np.ndarray]) -> dict[str, np.ndarray]:
        """
        Compute the temperature correction based on the junction temperature derivative.

        Args:
            junction_derivative (dict[str, np.ndarray]) ➜ Time values and the corresponding junction-temperature derivative.

        Returns:
            correction_results (dict[str, np.ndarray]) ➜ A dictionary containing the time array and the corresponding temperature correction.
        """
        correction_factor = (SPECIFIC_HEAT / (2 * THERMAL_CONDUCTIVITY)) * (THERMO_DIAMETER / 2)**2 * np.log(AIR_DIAMETER / THERMO_DIAMETER)
        
        # ! EQUATION 1 FROM EXPERIMENTS HANDOUT ! 
        temperature_correction = correction_factor * junction_derivative["junction_derivative"]
        
        correction_results = {
            "time": junction_derivative["time"],
            "temperature_correction": temperature_correction
        }
        
        
        return correction_results


# * MAIN *
# ? ================================================================ ?

def main():
    """
    Script to process cylinder data, compute temperature corrections, and generate corresponding plots.
    """
    # Parse commands
    parser = ap.ArgumentParser(description="Process cylinder data")
    parser.add_argument('cylinder_file', type=str, help='The name of the txt file containing cylinder data.')

    # Parse argument command
    # ! python "(file_path)ExperimentsFiniteDifferences.py" "(file_path)Cylinder.txt" !
    args = parser.parse_args()

    try:
        cylinder_data = process_cylinder_data(args.cylinder_file)
        
        # Output success message
        print(f"✅ Successfully read cylinder data from {args.cylinder_file}.")
        
    except FileNotFoundError:
        print(f"❌ The file {args.cylinder_file} was not found.")
    except Exception as e:
        print(f"❌ An error occurred: {e}")
     
    cylinder_data = np.asarray(cylinder_data)
    
    # Initialize dictionary to store temperature correction results for each experimental step
    temperature_correction_results = {}
    
    # Compute temperature corrections for each step in the experiment
    for step, step_info in STEP_INFO.items():
        approximate_derivative = ApproximateDerivative(cylinder_data, step_info["step"])
        junction_derivative = approximate_derivative.compute_junction_temperature()
        temperature_correction_results[step] = approximate_derivative.compute_temperature_correction(junction_derivative)
    
    temperature_correction_figure = plot_temperature_correction(temperature_correction_results)
    
    # Create dictionary to store results
    figure_dictionary = os.path.join(os.path.dirname(__file__), '..', 'output')
    os.makedirs(figure_dictionary, exist_ok=True)
    
    # Save figure as PDF
    figure_file_path = os.path.join(figure_dictionary, 'temperature_correction.pdf')
    temperature_correction_figure.savefig(figure_file_path)
    
    # Success message
    print(f"✅ Temperature correction figure saved successfully at: {figure_file_path}.")
    
        
        
# * EXECUTE *
# ? ================================================================ ?
if __name__ == "__main__":
    main()