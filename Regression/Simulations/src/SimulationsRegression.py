# --- coding: utf-8 -*-
"""
TITLE = Regression Laplace Operator
DATE  = 2026.10.30
_____________________________________________________________________
DESCRIPTION:
Write a point cloud difference heat equation solver based on linear regression.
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

from scipy.spatial import KDTree

# * CONSTANTS *
# ? ================================================================ ?
CYLINDER_RADIUS = 1.0
TARGET_SPACING = 0.1
NEIGHBOR_NODES = 16

SOURCE_TERM = 100.0
BOUNDARY_AMPLITUDE = 10.0
BOUNDARY_FREQUENCY = 3.0
TARGET_NODE = np.array([0.55,0.45])

# * FUNCTION *
# ? ================================================================ ?

def setup_figure() -> tuple[plt.Figure, plt.Axes]:
    """
    General function to setup a Matplotlib figure and axes.

    Returns:
        figure (plt.Figure): A Matplotlib figure object.
        axes (plt.Axes): A Matplotlib axes object.
    """
    figure = plt.figure()
    
    axes = figure.add_subplot(111)
    axes.set_aspect('equal')
    axes.set_adjustable('box')
    axes.set_frame_on(True)
    
    
    return figure, axes


def plot_point_cloud(coordinates: np.ndarray, boundary_mask: np.ndarray, neighbor_indices: np.ndarray, selected_node: int) -> plt.Figure:
    """
    Plot the circular point cloud.
    
    Args:
        coordinates (np.ndarray): Node coordinates.
        boundary_mask (np.ndarray): Boolean array for boundary nodes.
        neighbor_indices (np.ndarray): Neighbor indices for each node.
        selected_node (int): Index of the selected node.
    
    Returns:
        point_cloud_figure (plt.Figure): The plot figure.

    """
    point_cloud_figure, point_cloud_axes = setup_figure()

    boundary_coordinates = coordinates[boundary_mask]
    closed_boundary = np.vstack([boundary_coordinates, boundary_coordinates[0]])

    selected_coordinates = coordinates[selected_node]
    local_neighbors = neighbor_indices[selected_node]

    surrounding_neighbors = local_neighbors[local_neighbors != selected_node]
    neighbor_coordinates = coordinates[surrounding_neighbors]

    point_cloud_axes.plot(closed_boundary[:,0], closed_boundary[:,1], color='red', linestyle='-', linewidth=4, zorder=1)
    point_cloud_axes.scatter(coordinates[:,0], coordinates[:,1], color='black', s=10)
    point_cloud_axes.scatter(neighbor_coordinates[:, 0], neighbor_coordinates[:, 1], color='orange', marker='x', s=90, linewidth=2)
    point_cloud_axes.scatter(selected_coordinates[0], selected_coordinates[1], color='blue', marker='+', s=90, linewidth=2)

    tick_positions = np.linspace(-CYLINDER_RADIUS, CYLINDER_RADIUS, 5)
    point_cloud_axes.set_xlabel(r'Position, $x$ [m]')
    point_cloud_axes.set_ylabel(r'Position, $y$ [m]')
    point_cloud_axes.set_xticks(tick_positions)
    point_cloud_axes.set_yticks(tick_positions)

    point_cloud_figure.tight_layout()
    
    
    return point_cloud_figure


def plot_matrix_sparsity(system_matrix: np.ndarray, boundary_mask: np.ndarray, coordinates: np.ndarray) -> plt.Figure:
    """
    Plot the sparsity pattern of the system matrix.
    
    Args:
        system_matrix (np.ndarray): The system matrix.
        boundary_mask (np.ndarray): Boolean array for boundary nodes.
        coordinates (np.ndarray): Node coordinates.
    
    Returns:
        sparsity figure (plt.Figure): Matrix sparsity plot.
    """
    sparsity_figure, sparsity_axes = setup_figure()

    boundary_indices = np.flatnonzero(boundary_mask)
    interior_indices = np.flatnonzero(~boundary_mask)
    
    interior_radii = np.round(np.linalg.norm(coordinates[interior_indices], axis=1), decimals=12)
    
    ring_order = np.argsort(-interior_radii, kind='stable')
    interior_indices = interior_indices[ring_order]
    
    node_order = np.concatenate([boundary_indices, interior_indices])
    
    display_matrix = system_matrix[np.ix_(node_order, node_order)]
    
    node_count = display_matrix.shape[0]
    boundary_count = len(boundary_indices)
    
    row_indices, column_indices = np.nonzero(display_matrix)
    
    coefficient_values = display_matrix[row_indices, column_indices]
    coefficient_limit = np.max(np.abs(coefficient_values))

    sparsity_figure.canvas.draw()
    axes_height_inches = (sparsity_axes.get_window_extent().height / sparsity_figure.dpi)
    marker_width_points = (0.8 * axes_height_inches * 72.0 / node_count)
    
    color_map = plt.get_cmap('RdYlBu_r', 24)
    coefficient_plot = sparsity_axes.scatter(column_indices, row_indices, s=marker_width_points, c=coefficient_values, cmap=color_map, vmin=-coefficient_limit, vmax=coefficient_limit, marker='s', linestyle='None')
    
    partition_position = boundary_count - 0.5
    sparsity_axes.axhline(partition_position, color='black', linewidth=0.7)
    sparsity_axes.axvline(partition_position, color='black', linewidth=0.7)
    sparsity_axes.set_xlabel(r'Column, $j$ [#]')
    sparsity_axes.set_ylabel(r'Row, $i$ [#]')
    sparsity_axes.set_xticks([])
    sparsity_axes.set_yticks([])
    sparsity_axes.xaxis.set_label_position('top')
    sparsity_axes.set_xlim(-0.5, node_count - 0.5)
    sparsity_axes.set_ylim(node_count - 0.5, -0.5)
    
    color_bar = sparsity_figure.colorbar(coefficient_plot, ax=sparsity_axes)
    color_bar.set_label(r'Coefficient Magnitude, $A_{ij}$ [$m^{-2}$]')
    
    sparsity_figure.tight_layout()
    
    
    return sparsity_figure


def plot_temperature_field(coordinates: np.ndarray, temperatures: np.ndarray, boundary_mask: np.ndarray) -> plt.Figure:
    """
    Plot the temperature field.
    
    Args:
        coordinates (np.ndarray): Node coordinates.
        temperatures (np.ndarray): Temperature at nodes.
        boundary_mask (np.ndarray): Boolean array for boundary nodes.
    
    Returns:
        temperature_figure (plt.Figure): Temperature field figure.
    """
    temperature_figure, temperature_axes = setup_figure()
    temperature_axes.set_rasterization_zorder(1)
    
    position_x = coordinates[:, 0]
    position_y = coordinates[:, 1]
    
    boundary_coordinates = coordinates[boundary_mask]
    closed_boundary = np.vstack([boundary_coordinates, boundary_coordinates[0]])
    
    contour_filled = temperature_axes.tricontourf(position_x, position_y, temperatures, levels=15, antialiased=False, zorder=0)
    temperature_axes.plot(closed_boundary[:, 0], closed_boundary[:, 1], color="red", linewidth=4, zorder=2)
    temperature_axes.scatter(position_x, position_y, color='black', s=10, zorder=3)
    
    tick_positions = np.linspace(-CYLINDER_RADIUS, CYLINDER_RADIUS, 5)
    plot_limit = 1.1 * CYLINDER_RADIUS
    temperature_axes.set_xlabel(r'Position, $x$ [m]')
    temperature_axes.set_ylabel(r'Position, $y$ [m]')
    temperature_axes.set_xticks(tick_positions)
    temperature_axes.set_yticks(tick_positions)
    temperature_axes.set_xlim(-plot_limit, plot_limit)
    temperature_axes.set_ylim(-plot_limit, plot_limit)
    
    color_bar = temperature_figure.colorbar(contour_filled, ax=temperature_axes)
    color_bar.set_label(r'Temperature [$^\circ$C]')
    
    
    temperature_figure.tight_layout()


    return temperature_figure


# * CLASSES *
# ? ================================================================ ?

class MeshGeneration:
    """
    Generate ring mesh for the cylinder. Identify nearest neighbors.
    
    Attributes:
        coordinates (np.ndarray): Node coordinates.
        neighbor_indices (np.ndarray): Local node indices.
        boundary_mask (np.ndarray): Boolean mask for boundary nodes.
        neighbor_indices (np.ndarray): Local node indices.
        neighbor_distances (np.ndarray): Local node distances.

    """
    
    def __init__(self, radius: float, spacing: float) -> None:
        """
        Initializes a new instance of the MeshGeneration class.
        
        Args:
            radius (float): Radius of the cylinder
            spacing (float): Target spacing between points
        """
        self.radius = radius
        self.spacing = spacing
        

    def generate_mesh(self) -> None:
        """
        Generate a circular point cloud for the mesh and set boundary mask
        """
        coordinates = [[0.0, 0.0]]
        boundary_mask = [False]
        
        # ! EQUATION 5 FROM HANDOUT
        ring_count = int(np.floor(self.radius / self.spacing))
        
        # ! EQUATION 6 FROM HANDOUT
        ring_radii = np.linspace(0, self.radius, ring_count)

        for ring_index in range(1, ring_count):
            ring_radius = ring_radii[ring_index]
            
            # ! EQUATION 7 FROM HANDOUT
            point_count = int(np.floor((2.0 * np.pi * ring_radius / self.spacing)))
            
            # ! EQUATION 8 FROM HANDOUT
            angle = np.linspace(0, 2.0 * np.pi, point_count, endpoint=False)
            
            # ! EQUATION 9 FROM HANDOUT
            positions_x = ring_radius * np.cos(angle)
            positions_y = ring_radius * np.sin(angle)

            is_boundary = ring_index == ring_count - 1
            
            for position_x, position_y in zip(positions_x, positions_y):
                coordinates.append([position_x, position_y])
                boundary_mask.append(is_boundary)
        
        self.coordinates = np.array(coordinates)
        self.boundary_mask = np.array(boundary_mask)
    

    def identify_neighbors(self, neighbor_count: int) -> None:
        """
        Identify the nearest nodes using Euclidean distance
        
        Args:
            neighbor_count (int): Number of neighbors in each local neighborhood, including itself
        """
        tree = KDTree(self.coordinates)
        
        distances, indices = tree.query(self.coordinates, k=neighbor_count, eps=0.0, p=2)
        
        self.neighbor_indices = indices
        self.neighbor_distances = distances


class CoefficientDetermination:
    """
    Construct local Laplacian operators using weighted quadratic polynomial regression.
    
    Attributes:
        coordinates (np.ndarray): Node coordinates.
        neighbor_indices (np.ndarray): Local node indices.
        neighbor_distances (np.ndarray): Local node distances.
    """
    
    def __init__(self, coordinates: np.ndarray, neighbor_indices: np.ndarray, neighbor_distances: np.ndarray) -> None:
        """
        Initializes a new instance of the CoefficientDetermination class.
        
        Args:
            coordinates (np.ndarray): Node coordinates.
            neighbor_indices (np.ndarray): Local node indices for each node.
            neighbor_distances (np.ndarray): Local node distances.
        """
        self.coordinates = coordinates
        self.neighbor_indices = neighbor_indices
        self.neighbor_distances = neighbor_distances


    def build_polynomial_matrix(self, node_index: int) -> np.ndarray:
        """
        Construct quadratic polynomial matrix for a node.
        
        Args:
            node_index (int): Index of the node.
        
        Returns:
            polynomial_matrix (np.ndarray): Matrix for a local node.
        """
        node_coordinates = self.coordinates[node_index]
        local_neighbors = self.neighbor_indices[node_index]
        local_coordinates = self.coordinates[local_neighbors]
        
        # ! EQUATION 11 FROM HANDOUT
        displacements = local_coordinates - node_coordinates
        displacement_x = displacements[:, 0]
        displacement_y = displacements[:, 1]
        
        # ! EQUATION 16 & 17 FROM HANDOUT 
        polynomial_matrix = np.column_stack((np.ones_like(displacement_x), displacement_x, displacement_y, displacement_x**2, displacement_x * displacement_y, displacement_y**2))
        
        
        return polynomial_matrix
    
    
    def calculate_laplacian_coefficients(self, node_index: int) -> np.ndarray:
        """
        Calculate weighted regression coefficients for local Laplacian.
        
        Args:
            node_index (int): Index of the node where Laplacian is computed.
        
        Returns:
            laplacian_coefficients (np.ndarray): Laplacian coefficients for a local node.
        """
        polynomial_matrix = self.build_polynomial_matrix(node_index)
        
        # ! EQUATION 18 FROM HANDOUT
        local_distances = self.neighbor_distances[node_index]
        maximum_distance = local_distances.max()
        
        distance_weights = 1.0 / (1.0 + np.sqrt((2.0 * local_distances) / maximum_distance))
        
        weighting_matrix = np.diag(distance_weights)
        weighted_matrix = weighting_matrix @ polynomial_matrix
        
        # ! EQUATION 19 FROM HANDOUT
        inverse_matrix = np.linalg.inv(weighted_matrix.T @ weighted_matrix)
        
        # ! EQUATION 20 FROM HANDOUT
        coefficients = inverse_matrix @ weighted_matrix.T @ weighting_matrix
        
        # ! EQUATION 21 FROM HANDOUT
        laplacian_vector = np.array([0.0, 0.0, 0.0, 2.0, 0.0, 2.0])
        
        # ! EQUATION 22 FROM HANDOUT
        laplacian_coefficients = laplacian_vector @ coefficients
        
        
        return laplacian_coefficients
    

class HeatEquationSolver:
    """
    Build and solve the heat equation with fixed boundary temperatures.
    
    Attributes:
        mesh (MeshGeneration): Generate mesh with neighbors.
        coefficients (CoefficientDetermination): Local laplacian coefficients.
        system_matrix (np.ndarray): System matrix.
        source_vector (np.ndarray): Source vector.
    """
    
    def __init__(self, mesh: MeshGeneration, coefficients: CoefficientDetermination) -> None:
        """
        Initializes a new instance of the HeatEquationSolver class.
        
        Args:
            mesh (MeshGeneration): Generated mesh.
            coefficients (CoefficientDetermination): Local laplacian coefficients.
        """
        self.mesh = mesh
        self.coefficients = coefficients


    def build_system(self, source_term: float, boundary_amplitude: float, boundary_frequency: float) -> None:
        """
        Build the system for the heat equation.
        
        Args:
            source_term (float): Source term in the equation.
            boundary_amplitude (float): Amplitude of boundary condition.
            boundary_frequency (float): Frequency of boundary condition.
        """
        node_count = len(self.mesh.coordinates)
        
        self.system_matrix = np.zeros((node_count, node_count))
        self.source_vector = np.zeros(node_count)
        
        for node_index in range(node_count):
            if self.mesh.boundary_mask[node_index]:
                position_x, position_y = self.mesh.coordinates[node_index]
                angle = np.arctan2(position_y, position_x)
                
                # ! EQUATION 25 FROM HANDOUT
                boundary_temperature = boundary_amplitude * np.cos(boundary_frequency * angle)
                
                # ! EQUATION 28 FROM HANDOUT
                self.system_matrix[node_index, node_index] = 1.0
                self.source_vector[node_index] = boundary_temperature

            else:
                local_neighbors = self.mesh.neighbor_indices[node_index]
                laplacian_coefficients = self.coefficients.calculate_laplacian_coefficients(node_index)
                
                # ! EQUATION 27 & 28 FROM HANDOUT
                self.system_matrix[node_index, local_neighbors] = laplacian_coefficients
                self.source_vector[node_index] = -source_term


    def solve_linear_system(self) -> np.ndarray:
        """
        Solves the linear system for the heat equation.

        Returns:
            temperatures (np.ndarray): Node temperatures.
        """
        # ! EQUATION 29 FROM HANDOUT
        temperatures = np.linalg.solve(self.system_matrix, self.source_vector)
        
        
        return temperatures
        

# * MAIN *
# ? ================================================================ ?

def main():
    """
    Heat equation solver based on linear regression.
    """
    mesh = MeshGeneration(CYLINDER_RADIUS, TARGET_SPACING)
    mesh.generate_mesh()
    mesh.identify_neighbors(NEIGHBOR_NODES)
    
    selected_node = int(np.argmin(np.linalg.norm(mesh.coordinates - TARGET_NODE, axis=1)))
    
    coefficients = CoefficientDetermination(mesh.coordinates, mesh.neighbor_indices, mesh.neighbor_distances)
    
    solver = HeatEquationSolver(mesh, coefficients)
    solver.build_system(SOURCE_TERM, BOUNDARY_AMPLITUDE, BOUNDARY_FREQUENCY)
    temperature = solver.solve_linear_system()
    
    point_cloud_figure = plot_point_cloud(mesh.coordinates, mesh.boundary_mask, mesh.neighbor_indices, selected_node)
    sparsity_figure = plot_matrix_sparsity(solver.system_matrix, mesh.boundary_mask, mesh.coordinates)
    temperature_figure = plot_temperature_field(mesh.coordinates, temperature, mesh.boundary_mask)
    
    figure_directory = os.path.join(os.path.dirname(__file__), '..', 'output')
    os.makedirs(figure_directory, exist_ok=True)
    
    point_cloud_file = os.path.join(figure_directory, 'point_cloud.pdf')
    point_cloud_figure.savefig(point_cloud_file)
    
    sparsity_file = os.path.join(figure_directory, 'sparsity_matrix.pdf')
    sparsity_figure.savefig(sparsity_file)
    
    temperature_file = os.path.join(figure_directory, 'temperature_field.pdf')
    temperature_figure.savefig(temperature_file)

        
        
# * EXECUTE *
# ? ================================================================ ?
if __name__ == "__main__":
    main()