# --- coding: utf-8 -*-
"""
TITLE = Savtisky-Golay Smoother & Savtisky-Golay Differentiation
DATE  = 2026.10.28
_____________________________________________________________________
DESCRIPTION:
Write a code which applies Savitsky-Golay filtering to smooth temperature versus time data for water in a phase-change coffee cup.
Write a code which applies Savitsky-Golay filtering to compute smooth derivative approximations to transient temperature data from brass cylinder cooled by wind tunnel flow.
Use root finding or optimization methods found in scipy to fit the provided vortex velocity profile to the given data.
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
import os

# ! PROJECT MODULES !


# * CONSTANTS *
# ? ================================================================ ?


# * FUNCTION *
# ? ================================================================ ?

def process_data(file_path: str, file_name: str) -> list:
    """
    Summary of what the function does
    
    Args:
    
    
    Returns:
    
    
    Raises:
    
    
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


def function_name():
    """
    Summary of what the function does
    
    Args:
    
    
    Returns:
    
    
    Raises:
    
    
    """
    
    
    
    pass

# * CLASSES *
# ? ================================================================ ?

class ClassName:
    """
    Summary of what the class does
    
    Attributes:
    
    
    Raises:
    
    
    """
    
    def __init__(self):
        """
        Initializes a new instance of the ClassName class.
        
        Args:


        Raises:
        
        
        """
        
        
        pass

    def method_name(self):
        """
        Summary of what the method does
        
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
    
    
    Raises:
    
    """
    parser = ap.ArgumentParser(description="Process Data Files")
    parser.add_argument("-i", "--input", type=str, help="Path to input data files")
    parser.add_argument("-o", "--output", type=str, help="Path to output results files")
    parser.add_argument("-c", "--Cylinder_data", type=str, help="Path to cylinder data files")
    parser.add_argument("-pc", "--Phase_change_data", type=str, help="Path to phase change data files")
    parser.add_argument("-v", "--vortex_data", type=str, help="Path to vortex data files")
    
    args = parser.parse_args()
    
    try:
        cylinder_data = process_data(args.Cylinder_data, "cylinder")
        phase_change_data = process_data(args.Phase_change_data, "phase")
        vortex_data = process_data(args.vortex_data, "vortex")
    
    except Exception as e:
        print(f"Error: {e}")
    

         
# * EXECUTE *
# ? ================================================================ ?
if __name__ == "__main__":
    main()