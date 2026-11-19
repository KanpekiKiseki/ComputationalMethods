# --- coding: utf-8 -*-
"""
TITLE = Experiments Numerical Integration
DATE  = 2026.11.18
_____________________________________________________________________
DESCRIPTION:
Discretely Sampled Data Integration
- Read the stress strain curve data in the provided file and compute the 
  material resilience using numerical integration scheme on the measurement samples.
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
import argparse as ap
import numpy as np
import os

from scipy.optimize import brentq

# * VARIABLES *
# ? ================================================================ ?
ELASTIC_STRAIN_MIN = 0.0
ELASTIC_STRAIN_MAX = 0.0015
YIELD_STRAIN_MIN = 0.0030
YIELD_STRAIN_MAX = 0.0055

POLYNOMIAL_DEGREE = 5
STRAIN_TOLERANCE = 1.0e-12

OFFSET_STRAIN = 0.002

PASCALS_KILOPASCALS = 1000.0
PASCALS_MEGAPASCALS = 1000000.0
METERS_MILLIMETERS = 1000.0

# * FUNCTION *
# ? ================================================================ ?

def process_data(file_path: str) -> np.ndarray:
    """
    Read stress-strain measurements and save a processed copy.

    Args:
        file_path (str): Path to the stress-strain data file.

    Returns:
        stress_strain_data (np.ndarray): Strain [-] and stress [Pa] measurements.
    """
    stress_strain_data = []

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if not line or line.startswith("#"):
                continue

            stress_strain_data.append(
                [float(value) for value in line.split()]
            )

    stress_strain_data = np.asarray(stress_strain_data, dtype=float)

    processed_directory = os.path.join(os.path.dirname(__file__), '..', 'data/processed')
    os.makedirs(processed_directory, exist_ok=True)

    processed_file_path = os.path.join(processed_directory, "stress_strain.txt")

    with open(processed_file_path, "w", encoding="utf-8") as processed_file:
        for row in stress_strain_data:
            processed_file.write(f"{row[0]} {row[1]}\n")

    return stress_strain_data


def setup_figure() -> tuple[plt.Figure, plt.Axes]:
    """
    General function to setup a Matplotlib figure and axes.

    Returns:
        figure (plt.Figure): A Matplotlib figure object.
        axes (plt.Axes): A Matplotlib axes object.
    """
    # Create figure
    figure = plt.figure()

    # Create axes
    axes = figure.add_subplot(1, 1, 1)
    axes.set_aspect('auto')
    axes.set_adjustable("datalim")
    axes.set_frame_on(True)


    return figure, axes


def plot_stress_strain(strain: np.ndarray, stress: np.ndarray, elastic_coefficients: np.ndarray, 
                  polynomial_coefficients: np.ndarray, yield_strain: float, yield_stress: float, 
                  integration_strain: np.ndarray, integration_stress: np.ndarray, resilience: float) -> plt.Figure:
    """
    Plot stress-strain data with integration results.
    
    Args:
        strain (np.ndarray): Strain data.
        stress (np.ndarray): Stress data.
        elastic_coefficients (np.ndarray): Elastic constants.
        polynomial_coefficients (np.ndarray): Polynomial fit coefficients.
        yield_strain (float): Yield strain.
        yield_stress (float): Yield stress.
        integration_strain (np.ndarray): Strain for integration.
        integration_stress (np.ndarray): Stress for integration.
        resilience (float): Resilience value.
    
    Returns:
        stress_strain_figure (plt.Figure): Stress-strain curve through yield point.
    """
    stress_strain_figure, stress_strain_axes = setup_figure()
    
    stress_strain_axes.set_xlabel(r"Strain, $\epsilon$ [mm/m]")
    stress_strain_axes.set_ylabel(r"Stress, $\sigma$ [kPa]")
    
    experimental_line, = stress_strain_axes.plot(strain * METERS_MILLIMETERS, stress / PASCALS_KILOPASCALS, color="#450075", marker='3', markersize='5', linestyle='None', label='Experimental Data')
    
    elastic_positions = np.linspace(0, YIELD_STRAIN_MIN, 100)
    elastic_line, = stress_strain_axes.plot(elastic_positions * METERS_MILLIMETERS, np.polyval(elastic_coefficients, elastic_positions) / PASCALS_KILOPASCALS, color='#FF9000', linestyle='-', label="Young's Modulus")
    
    yield_line = stress_strain_axes.axhline(yield_stress / PASCALS_KILOPASCALS, color='black', linestyle='--', label='Yield Stress')
    
    resilience_area = stress_strain_axes.fill_between(integration_strain * METERS_MILLIMETERS, integration_stress / PASCALS_KILOPASCALS, facecolor='None',edgecolor='#FF00A2', hatch='///', linewidth=0.8, label='Resilience')
    
    resilience_text, = stress_strain_axes.plot(
        [], [], linestyle='None', label=rf"$\mathbf{{R}}$ = {resilience:.2f} J/m$^3$"
    )
    sample_text, = stress_strain_axes.plot(
        [], [], linestyle='None', label=rf"$\mathbf{{N}}$ = {len(strain)}"
    )
    modulus_text, = stress_strain_axes.plot(
        [], [], linestyle='None',
        label=rf"$\mathbf{{E}}$ = {elastic_coefficients[0] / PASCALS_MEGAPASCALS:.2f} MPa"
    )
    yield_text, = stress_strain_axes.plot(
        [], [], linestyle='None', label=rf"$\mathbf{{Y}}$ = {yield_stress / PASCALS_KILOPASCALS:.2f} kPa"
    )
    
    stress_strain_axes.legend(handles=[experimental_line, elastic_line, yield_line, resilience_text, resilience_area, sample_text, modulus_text, yield_text],
                              loc='upper left', bbox_to_anchor=(1.02,1), borderaxespad=0)
    
    stress_strain_figure.tight_layout()
    
    return stress_strain_figure
    

# * CLASSES *
# ? ================================================================ ?

class StressStrainIntegration:
    """
    Summary of what the class does
    
    Attributes:
    
    
    Raises:
    
    
    """
    
    def __init__(self, stress_strain_data: np.ndarray) -> None:
        """
        Initializes a new instance of the StressStrainIntegration class.
        
        Args:
            stress_strain_data (np.ndarray): Stress-strain data.

        """
        self.strain = stress_strain_data[:,0]
        self.stress = stress_strain_data[:,1]


    def fit_elastic_region(self, min_strain: float, max_strain: float) -> np.ndarray:
        """
        Fit the elastic region of the stress-strain curve.
        
        Args:
            min_strain (float): Minimum strain for elastic fit.
            max_strain (float): Maximum strain for elastic fit.
        
        
        Returns:
            elastic_coefficients (np.ndarray): Young's modulus and stress intercept. 
        """
        elastic_mask = (self.strain >= min_strain) & (self.strain <= max_strain)
        
        # ! SECTION 3 FROM EXPERIMENTS HANDOUT !
        elastic_coefficients = np.polyfit(self.strain[elastic_mask], self.stress[elastic_mask], 1)
        
        
        return elastic_coefficients
    
    
    def fit_yield_region(self, min_strain: float, max_strain: float, polynomial_degree: int) -> np.ndarray:
        """
        Selects and fits the yield region.
        
        Args:
            min_strain (float): Minimum strain for yield fit.
            max_strain (float): Maximum strain for yield fit.
            polynomial_degree (int): Degree of polynomial fit.
        
        Returns:
            polynomial_coefficients (np.ndarray): Polynomial coefficients in descending order.
        """
        yield_mask = (self.strain >= min_strain) & (self.strain <= max_strain)
        
        # ! EQUATION 2 FROM EXPERIMENTS HANDOUT !
        polynomial_coefficients = np.polyfit(self.strain[yield_mask], self.stress[yield_mask], polynomial_degree)
        
        
        return polynomial_coefficients

    
    def yield_residual(self, strain: float, offset_coefficient: np.ndarray, polynomial_coefficients: np.ndarray) -> float:
        """
        Compute offset line stress minus fitted stress-strain curve.
        
        Args:
            strain (float): Strain value.
            offset_coefficient (np.ndarray): Offset line coefficients.
            polynomial_coefficients (np.ndarray): Fitted polynomial coefficients.
        
        Returns:
            stress_difference (float): Offset line minus polynomial stress.
        """
        stress_difference = np.polyval(offset_coefficient, strain) - np.polyval(polynomial_coefficients, strain)
        
        
        return stress_difference

    
    def identify_yield_point(self, elastic_coefficients: np.ndarray, polynomial_coefficients: np.ndarray, offset_strain: float, 
                             lower_strain: float, upper_strain: float, strain_tolerance: float) -> tuple[float, float]:
        """
        Find offset yield intersection.
        
        Args:
            elastic_coefficients (np.ndarray): Elastic fit coefficients.
            polynomial_coefficients (np.ndarray): Yield fit coefficients.
            offset_strain (float): Strain offset for yield.
            lower_strain (float): Lower bound for search.
            upper_strain (float): Upper bound for search.
            strain_tolerance (float): Tolerance for intersection.
    
        Returns:
            yield_strain (float): Strain at yield.
            yield_stress (float): Stress at yield.
        """
        youngs_modulus = elastic_coefficients[0]
        
        # ! EQUATION 3 FROM EXPERIMENTS HANDOUT !
        offset_coefficients = np.array([youngs_modulus, -youngs_modulus * offset_strain])
        
        # ? ROOT FINDING ?
        yield_strain = brentq(self.yield_residual, lower_strain, upper_strain, args=(offset_coefficients, polynomial_coefficients), xtol=strain_tolerance)
        yield_stress = np.polyval(polynomial_coefficients, yield_strain)
        
        
        return yield_strain, yield_stress
    
    
    def compute_resilience(self, yield_strain: float) -> tuple[float, np.ndarray, np.ndarray]:
        """
        Integrate measured stress using trapezoids.
        
        Args:
            yield_strain (float): Strain at yield.
        
        Returns:
            resilience (float): Area under stress-strain curve.
            integration_strain (np.ndarray): Strain values.
            integration_stress (np.ndarray): Stress values.

        """
        integration_mask = self.strain < yield_strain
        endpoint_stress = np.interp(yield_strain, self.strain, self.stress)
        integration_strain = np.append(self.strain[integration_mask], yield_strain)
        integration_stress = np.append(self.stress[integration_mask], endpoint_stress)
        
        # ! EQUATION 13 FROM NUMERICAL INTEGRATION HANDOUT !
        strain_intervals = np.diff(integration_strain)
        average_stress = (integration_stress[:-1] + integration_stress[1:]) / 2
        
        # ! EQUATION 1 FROM EXPERIMENTS HANDOUT !
        resilience = np.sum(strain_intervals * average_stress)
        
        
        return resilience, integration_strain, integration_stress
    

# * MAIN *
# ? ================================================================ ?

def main():
    """
    Process stress-strain data, calculate resilience, and plot results.
    """
    parser = ap.ArgumentParser(description="Process Data Files")
    parser.add_argument('stress_strain_file', type=str, help='Name of the txt file containing the stress strain data.')

    # ! python "(file_path)ExperimentsNumericalIntegration.py" "(file_path)StressStrain.txt" 
    args = parser.parse_args()

    try:
        stress_strain_data = process_data(args.stress_strain_file)

    except Exception as e:
        print(f"Error: {e}")
        
    # ? FIT ELASTIC & YIELD REGIONS ?
    stress_strain_integration = StressStrainIntegration(stress_strain_data)

    elastic_coefficients = stress_strain_integration.fit_elastic_region(ELASTIC_STRAIN_MIN, ELASTIC_STRAIN_MAX)
    polynomial_coefficients = stress_strain_integration.fit_yield_region(YIELD_STRAIN_MIN, YIELD_STRAIN_MAX, POLYNOMIAL_DEGREE)

    # ? IDENTIFY 0.2% OFFSET YIELD POINT ?
    yield_strain, yield_stress = stress_strain_integration.identify_yield_point(elastic_coefficients, polynomial_coefficients, OFFSET_STRAIN,YIELD_STRAIN_MIN, YIELD_STRAIN_MAX, STRAIN_TOLERANCE)

    # ? INTEGRATE MEASURED DATA ?
    resilience, integration_strain, integration_stress = (stress_strain_integration.compute_resilience(yield_strain))
    
    stress_strain_figure = plot_stress_strain(stress_strain_integration.strain, stress_strain_integration.stress, elastic_coefficients, 
                                                polynomial_coefficients, yield_strain, yield_stress, integration_strain, integration_stress, resilience)
    figure_directory = os.path.join(os.path.dirname(__file__), '..', 'output')
    os.makedirs(figure_directory, exist_ok=True)
    
    stress_strain_file = os.path.join(figure_directory, 'stress_strain.pdf')
    stress_strain_figure.savefig(stress_strain_file)
    

        
# * EXECUTE *
# ? ================================================================ ?
if __name__ == "__main__":
    main()