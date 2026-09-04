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

# * VARIABLES *
# ? ================================================================ ?


# * FUNCTION *
# ? ================================================================ ?

def read_transistor(file_path: str) -> list[list[float]]:
    """
    Reads transistor data from a specified text file.
    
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


def function_name():
    """
    Summary of what the function does
    
    Args:
    
    
    Returns:
    
    
    Raises:
    """
    
    
    pass

def function_name():
    """
    Summary of what the function does
    
    Args:
    
    
    Returns:
    
    
    Raises:
    """
    
    
    pass

# * MAIN *
# ? ================================================================ ?

def main():
    """
    Summary of what the main does
    
    Args:
    
    
    Returns:
    
    
    Raises:
    """
    # Parse commands
    parser = ap.ArgumentParser(description="Moore's Law Regression")
    parser.add_argument('transistor_file', type = str, help='The name of the txt file containing transistor data.')
    
    # Parse argument command
    # ! python (file_path)ExperimentReview.py (file_path)transistors.txt !
    args = parser.parse_args()

    try:
        
        transistor_data = read_transistor(args.transistor_file)
        
        # Output success message
        print(f"✅ Successfully read transistor data from {args.transistor_file}.")
        
    except FileNotFoundError:
        print(f"❌ The file {args.transistor_file} was not found.")
    except Exception as e:
        print(f"❌ An error occurred: {e}")
        

        
# * EXECUTE *
# ? ================================================================ ?
if __name__ == "__main__":
    main()