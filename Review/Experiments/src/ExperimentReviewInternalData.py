# --- coding: utf-8 -*-
"""
TITLE = Moore's Law Regression
DATE  = 2026.09.11
_____________________________________________________________________
DESCRIPTION:
Plot the transistor count versus year for computer processors and the appropriate regression line.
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

# * FUNCTION *
# ? ================================================================ ?

def process_transistor_data(file_path : str) -> list[list[float]]:
    """
    Reads transistor data from a specified text file. 
    Save the processed coordinates to a text file for future reference.
    
    Args:
        file_path (str) ➜ The path to the text file containing transistor data.
    
    Returns:
        coordinates (list[list[float]]) ➜ A list of [time, transistors] coordinate pairs.
    """
    # Initialize an empty list to store the coordinates
    coordinates = []
    
    # Open the file and read its contents except the header line
    with open(file_path, 'r') as file:
        next(file)  
        
        # Iterate through each line in the file, skipping empty lines and comments
        # Convert each line into a list of floats representing [time, transistors]
        for line in file:

            line = line.strip()
            
            if not line or line.startswith('#'):
                continue
            
            coordinates.append([float(value) for value in line.split()])

    # Store coordinates in a text file for future reference
    processed_data_directory = os.path.join(os.path.dirname(__file__), '..', 'data/processed')
    os.makedirs(processed_data_directory, exist_ok=True)
    
    # Save the coordinates to a text file
    processed_data_file_path = os.path.join(processed_data_directory, "transistor_data.txt") 
    
    # Save the coordinates to the text file
    with open(processed_data_file_path, 'w', encoding='utf-8') as file:
        
        for coordinate in coordinates:
            file.write(f"{coordinate[0]} {coordinate[1]}\n")


    return coordinates
    
    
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


def plot_transistor_figure(time_values : list[float], transistor_values : list[float], doubling_time : float, initial_count : float) -> plt.figure:
    """
    Plots the transistor data & regression line on a Matplotlib figure.
    
    Args:
        time_values (list[float]) ➜ A list of time values.
        transistor_values (list[float]) ➜ A list of regression transistor counts corresponding to the times.
        doubling_time (float) ➜ The doubling time of the transistor count.
        initial_count (float) ➜ The initial transistor count at the start of the observation period.
    
    Returns:
        transistor_figure (plt.figure) ➜ A Matplotlib figure object containing the plotted transistor data.
    """
    # Setup figure and axes
    transistor_figure, transistor_axes = setup_figure()
    
    # Axes labels
    transistor_axes.set_xlabel("Time, t, [yr]")
    transistor_axes.set_ylabel("Count, N[#]")
    transistor_axes.set_yscale("log")
    transistor_axes.yaxis.set_major_locator(plt.LogLocator(base=10.0, subs=(1.0,), numticks=6))
    transistor_axes.minorticks_off()
    
    # Plot transistor data
    transistor_axes.plot(time_values, transistor_values, marker='+', linestyle='None', label='Data')

    # Regression Label
    fit_label = (
        "Fit\n"
        rf"| $A = {initial_count:.2f}$" "\n"
        rf"| $\tau_2 = {doubling_time:.2f}\,\mathrm{{yr}}$"
    )

    # Plot regression line
    regression_time_values, regression_transistor_values = compute_regression_values(time_values, doubling_time, initial_count)
    transistor_axes.plot(regression_time_values, regression_transistor_values, linestyle='-', color='orange',label=fit_label)
    transistor_axes.legend()


    return transistor_figure
    

def regression_analysis(time_values: list[float], transistor_values: list[float]) -> tuple[float, float]:
    """
    Performs regression analysis by transforming the model from real space and time to a fitting space suitable for linear regression.
    
    Args:
        time_values (list[float]) ➜ A list of time values.
        transistor_values (list[float]) ➜ A list of transistor counts corresponding to the times.
    
    Returns:
        slope (float) ➜ The slope of the regression line.
        intercept (float) ➜ The intercept of the regression line.
    
    """
    # Extract initial time from time values
    initial_time = time_values[0]
    
    # ? Regression Analysis ?
    # ! EQUATION 2 FROM EXPERIMENT HANDOUT
    elapsed_time = [time - initial_time for time in time_values]
    
    # ! EQUATION 3 FROM EXPERIMENT HANDOUT
    log_transistor_values = [np.log(count) for count in transistor_values]

    # ? Linear Regression ? 
    slope, intercept = np.polyfit(elapsed_time, log_transistor_values, 1)
    
    # ! EQUATION 5 FROM EXPERIMENT HANDOUT
    doubling_time = np.log(2) / slope
    
    # ! EQUATION 6 FROM EXPERIMENT HANDOUT
    initial_count = np.exp(intercept)


    return doubling_time, initial_count


def compute_regression_values(time_values : list[float], doubling_time : float, initial_count : float) -> tuple[list[float], list[float]]:
    """
    Computes the regression values (transistor counts) based on the doubling time and initial count.
    
    Args:
        time_values (list[float]) ➜ A list of time values.
        doubling_time (float) ➜ The doubling time of the transistor count.
        initial_count (float) ➜ The initial transistor count at the start of the observation period.

    Returns:
        regression_time_values (list[float]) ➜ A list of time values corresponding to the regression model.
        regression_transistor_values (list[float]) ➜ A list of transistor counts computed based on the regression model.
    """
    # Convert time values to numpy array
    regression_time_values = np.array(time_values)
    
    # Initial time for regression
    initial_time = regression_time_values.min()
    
    # ? Compute Regression Transistor Values ?
    # ! EQUATION 2 FROM EXPERIMENT HANDOUT
    regression_transistor_values = initial_count * np.exp(((regression_time_values - initial_time) / doubling_time) * np.log(2))
    
    
    return regression_time_values, regression_transistor_values
    


# * MAIN *
# ? ================================================================ ?

def main():
    """
    Validate Moore's Law regression analysis by reading transistor data, performing regression, and plotting results.
    
    Raises:
        FileNotFoundError ➜ If the specified file is not found.
        Exception ➜ For any I/O errors or issues while reading the file.
    """
    # Parse commands
    parser = ap.ArgumentParser(description="Moore's Law Regression")
    parser.add_argument('transistor_file', type = str, help='The name of the txt file containing transistor data.')
    
    # Parse argument command
    # ! python "(file_path)ExperimentReview.py" "(file_path)transistors.txt" !
    args = parser.parse_args()

    try:
        
        transistor_data = process_transistor_data(args.transistor_file)
        
        # Output success message
        print(f"✅ Successfully read transistor data from {args.transistor_file}.")
        
    except FileNotFoundError:
        print(f"❌ The file {args.transistor_file} was not found.")
    except Exception as e:
        print(f"❌ An error occurred: {e}")


    # ? Split Transistor Data ?
    # Time Values
    time_values = [time[0] for time in transistor_data]
    
    # Transistor Values
    transistor_values = [count[1] for count in transistor_data]
    transistor_values = [count * 1e3 for count in transistor_values]
    
    # ? Regression Analysis ?
    doubling_time, initial_count = regression_analysis(time_values, transistor_values)

    # ? Plot Transistor Counts vs. Time & Regression Curve ?
    transistor_figure = plot_transistor_figure(time_values, transistor_values, doubling_time, initial_count)
    
    # ? Results ?
    # Create dictionary to store results
    figure_dictionary = os.path.join(os.path.dirname(__file__), '..', 'output')
    os.makedirs(figure_dictionary, exist_ok=True)
    
    # Save figure as PDF
    figure_file_path = os.path.join(figure_dictionary, "transistor_figure.pdf")
    transistor_figure.savefig(figure_file_path)
    
    # Success message
    print(f"✅ Transistor figure saved successfully at: {figure_file_path}")

        
        
# * EXECUTE *
# ? ================================================================ ?
if __name__ == "__main__":
    main()