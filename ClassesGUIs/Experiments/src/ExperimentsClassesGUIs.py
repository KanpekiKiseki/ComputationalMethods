# --- coding: utf-8 -*-
"""
TITLE = Experiments Classes GUI
DATE  = 2026.10.14
_____________________________________________________________________
DESCRIPTION:
Empty Figure:
    Create a program which opens a window and adds the following graphical elements to it:
        - Main figure occupying most of the window
        - "File" menu with open, close and exit menu entries
        - Instructions label with "click" action clues

Open Data:
    Implement the "open" menu entry. It should open a file dialog for the user to select one of the provided data files.
    After successful selection, the data should be read from the file and plotted on the figure.

Analyze Data:
    Implement the "click" actions to select data for analysis.
    Be sure to compute the mean and standard deviation of only the selected data.
    Data selection should be visually indicated on the plot, and computed analysis must be displayed somehow.
    
Close Data:
    Implement the "close" menu entry. This should remove any loaded data and return the figure to its default (empty) state.
    
Bonus Results:
    Add a "save" menu entry which saves a figure to a file selected by the user with an appropriate dialog.
    In addition to the mean force and standard deviation, compute and display the uncertainty of the mean using the following formula:
        uncertainty = 1.96 *standard_deviation / (number_of_samples ** 0.5)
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
import tkinter as tk
import numpy as np

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.backend_bases import MouseButton
from matplotlib.figure import Figure
from tkinter import filedialog


# * CONSTANTS *
# ? ================================================================ ?

SPEED = 1.0     # [mm/s]
TRAVEL = 25.0   # [mm]
UNCERTAINTY_FACTOR = 1.96  

# * FUNCTION *
# ? ================================================================ ?

def load_data(filename: str) -> tuple[np.ndarray, np.ndarray]:
    """
    Read time, and force columns in the CSV's files.
    
    Args:
        filename (str): The path to the CSV file to be read.
    
    Returns:
        tuple[np.ndarray, np.ndarray]: Two 1D arrays containing the time and force data, respectively.
    """
    data = np.loadtxt(filename, delimiter=',', comments='#', skiprows=2)
    time = data[:, 0]
    force = data[:, 1]
    
    
    return time, force  


def analyze_data(force: np.ndarray) -> tuple[float, float, float]:
    """
    Calculate the mean, standard deviation, and uncertainty of the mean for the given force data.
    
    Args:
        force (np.ndarray): 1D array containing the selected force data.
    
    Returns:
        tuple[float, float, float]: A tuple containing the mean force, standard deviation, and uncertainty of the mean.
    """
    mean = float(np.mean(force))
    std_dev = float(np.std(force))
    uncertainty = UNCERTAINTY_FACTOR * std_dev / np.sqrt(force.size)
    
    
    return mean, std_dev, uncertainty


# * CLASSES *
# ? ================================================================ ?

class AdhesionApplication:
    """
    Sets up the adhesion application GUI, allowing users to load, analyze, and visualize force data.
    Provides methods to create the menu, labels, and figure for the GUI, as well as to load, close, and save data.
    """
    
    def __init__(self, root: tk.Tk) -> None:
        """
        Initializes a new instance of the AdhesionApplication class.
        
        Args:
            root (tk.Tk): The root Tkinter window.
        """
        self.root = root
        
        self.root.rowconfigure(2, weight=1)
        self.root.columnconfigure(0, weight=1)
        
        self.time = np.array([])
        self.force = np.array([])
        
        self.filename = None
        self.lower = self.upper = 0
        
        self.create_menu()
        self.create_labels()
        self.create_figure()
        
                
    def create_menu(self):
        """
        Creates the menu bar for the application, including the File menu with options to open, close, save, and exit.
        """
        menu = tk.Menu(self.root)
        file_menu = tk.Menu(menu, tearoff=0)
        
        file_menu.add_command(label="Open", command=self.open_data)
        file_menu.add_command(label="Close", command=self.close_data)
        file_menu.add_command(label="Save", command=self.save_data)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.destroy)
        
        menu.add_cascade(label="File", menu=file_menu)
        self.root.config(menu=menu)


    def create_labels(self):
        """
        Creates the informational label at the top of the application window.
        """
        tk.Label(self.root, text="Left Click ➜ Set Lower Bound | Right Click ➜ Set Upper Bound").grid(row=0, column=0, sticky="ew", padx=10, pady=10)

    
    def create_figure(self):
        """
        Creates the matplotlib figure and canvas for plotting the force data.
        """
        self.figure = Figure(figsize=(5, 4), dpi=100, constrained_layout=True)
        self.axes = self.figure.add_subplot(1, 1, 1)
        
        self.canvas = FigureCanvasTkAgg(self.figure, master=self.root)
        self.canvas.get_tk_widget().grid(row=2, column=0, sticky="nsew", padx=10, pady=10)
        self.canvas.mpl_connect("button_press_event", self.on_click)
        
        
        self.draw_plot()


    def draw_plot(self):
        """
        Draws the force vs. time plot, including the lower and upper bounds if set.
        """
        self.axes.clear()
        self.axes.set_xlabel(r"Time, $t$ [s]")
        self.axes.set_ylabel(r"Force, $F$ [N]")
        
        if self.time.size:
            lower, upper = sorted((self.lower, self.upper))
            
            selected = (self.time >= lower) & (self.time <= upper)
            
            mean, deviation, uncertainty = analyze_data(self.force[selected])
            
            self.axes.plot(self.time[selected], self.force[selected], color="Navy", marker="+", linestyle="", label="Included")
            self.axes.plot(self.time[~selected], self.force[~selected], color="darkorange", marker="x", linestyle="", label="Excluded")
            
            self.axes.axvline(lower, color="black", linestyle=":")
            self.axes.axvline(upper, color="black", linestyle=":")
            
            self.axes.axvspan(lower, upper, color="lightgray", alpha=0.3, label=f"Mean = {mean:.2f} N \nStDev = {deviation:.2f} N \nUncertainty = {uncertainty:.2f} N")
            self.axes.legend(loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=3)
            
        self.canvas.draw_idle()


    def on_click(self, event):
        """
        Handles mouse click events on the plot to set the lower or upper bound.
        
        Args:
            event: The mouse click event containing information about the click location.
        """
        if event.inaxes == self.axes:
            if event.button == MouseButton.LEFT:
                self.lower = event.xdata
            elif event.button == MouseButton.RIGHT:
                self.upper = event.xdata
                
        
        self.draw_plot()


    def open_data(self):
        """
        Opens a file dialog to select a CSV file and loads the time and force data from the selected file.
        """
        filename = filedialog.askopenfilename(parent=self.root, filetypes=[("CSV files", "*.csv"), ("All files", "*.*")])
        
        if not filename:
            return
        
        time, force = load_data(filename)
        
        self.time = time
        self.force = force
        
        
        self.draw_plot()

    
    def close_data(self):
        """
        Closes the currently loaded data and resets the plot.
        """
        self.time = np.array([])
        self.force = np.array([])
        self.lower = self.upper = 0
                
        
        self.draw_plot()

    
    def save_data(self):
        """
        Saves the current figure to a file.
        """
        filename = filedialog.asksaveasfilename(parent=self.root, defaultextension=".png", filetypes=[("PNG files", "*.png"), ("PDF document", "*.pdf"), ("SVG files", "*.svg"), ("All files", "*.*")])
        
        if not filename:
            return
        
        
        self.figure.savefig(filename)
    

# * MAIN *
# ? ================================================================ ?

def main():
    """
    Starts the adhesion force analysis application.
    """
    root = tk.Tk()
    root.title("Adhesion Force Analysis")
    app = AdhesionApplication(root)    
    root.mainloop()

        
        
# * EXECUTE *
# ? ================================================================ ?
if __name__ == "__main__":
    main()