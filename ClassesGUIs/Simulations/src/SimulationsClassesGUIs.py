# --- coding: utf-8 -*-
"""
TITLE = Plot Mandelbrot or Julia Fractals
DATE  = 2026.10.16
_____________________________________________________________________
DESCRIPTION:
Plot Mandelbrot:
    Plot the Mandelbrot fractal using functions and save the figure to a file.

Deploy Classes:
    Working from the previous example, create a class to represent an arbitrary view of the Mandelbrot fractal.
    The class must provide a method to plot the fractal and return a figure object.
    
Create Interface:
    Create a graphical user interface (GUI) using tkinter which permits the user to select a domain and other plotting parameters and then updates a built-in figure.
    
Bonus:
    Add a feature to the developed GUI to export the current figure to a file using an application menu. 
    Also add a combo box to control the color map used in the plot. 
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
import tkinter as tk
import numpy as np

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.backend_bases import MouseButton
from matplotlib.figure import Figure
from matplotlib import colormaps
from tkinter import ttk, filedialog


# * CONSTANTS *
# ? ================================================================ ?

X_LOW = -3.0
X_HIGH = 3.0
Y_LOW = -2.5
Y_HIGH = 2.5
X_COUNT = 300
Y_COUNT = 300
ITERATIONS = 50

EQUATIONS = ("Mandelbrot: z² + z₀", "Julia: z² - 1")

# Plotting parameters
COLOR_MAP = "viridis"
COLOR_MAPS = list(colormaps)


# * FUNCTION *
# ? ================================================================ ?

def orbit_life(seeds: np.ndarray, iterations: int, equation: str = EQUATIONS[0]) -> np.ndarray:
    """
    Calculates the number of iterations each point in the complex plane remains bounded for the given equation.
    
    Args:
        seeds (np.ndarray): The initial complex values for each point in the complex plane.
        iterations (int): The maximum number of iterations to perform.
        equation (str, optional): The equation to use for the fractal calculation. Defaults to EQUATIONS[0].
    
    Returns:
        life (np.ndarray): The number of iterations each point remains bounded for the given equation.
    """
    orbit_values = np.array(seeds, dtype=complex, copy=True)
    life = np.full(orbit_values.shape, iterations, dtype=int)
    activate = np.ones(orbit_values.shape, dtype=bool)
    
    constant = np.asarray(seeds) if equation == EQUATIONS[0] else -1
    
    for index in range(iterations):
        escaped = activate & (np.abs(orbit_values) > 2)
        life[escaped] = index
        activate[escaped] = False
        
        if not np.any(activate):
            break
        
        if equation == EQUATIONS[0]:
            orbit_values[activate] = orbit_values[activate] ** 2 + constant[activate]
        else:
            orbit_values[activate] = orbit_values[activate] ** 2 + constant


    return life


def calculate_fractal(real_component: np.ndarray, imaginary_component: np.ndarray, iterations: int, equation: str = EQUATIONS[0]) -> np.ndarray:
    """
    Calculates the fractal based on the given real and imaginary components, maximum iterations, and equation.
    
    Args:
        real_component (np.ndarray): The real part of the complex plane.
        imaginary_component (np.ndarray): The imaginary part of the complex plane.
        iterations (int): The maximum number of iterations to perform.
        equation (str, optional): The equation to use for the fractal calculation. Defaults to EQUATIONS[0].
    
    Returns:
        np.ndarray: The calculated fractal values.
    """
    seeds = real_component[None, :] + 1j * imaginary_component[:, None]
    
    
    return orbit_life(seeds, iterations, equation)


# * CLASSES *
# ? ================================================================ ?

class FractalApplication:
    """
    Application for visualizing Mandelbrot and Julia fractals using Tkinter and Matplotlib.
    
    Attributes:
        root (tk.Tk): The root Tkinter window.
    """
    
    def __init__(self, root: tk.Tk) -> None:
        """
        Initializes a new instance of the MandelbrotFractalApplication class.
        
        Args:
            root (tk.Tk): The root Tkinter window.
        """
        self.root = root
        self.root.rowconfigure(0, weight=1)
        self.root.columnconfigure(1, weight=1)
        
        self.equation = tk.StringVar(value=EQUATIONS[0])
        self.color_map = tk.StringVar(value=COLOR_MAP)
        
        # Placeholder Default Values for Entry Widgets
        self.default_placeholder = {
            "x_low": tk.StringVar(value=str(X_LOW)),
            "x_high": tk.StringVar(value=str(X_HIGH)),
            "y_low": tk.StringVar(value=str(Y_LOW)),
            "y_high": tk.StringVar(value=str(Y_HIGH)),
            "x_count": tk.StringVar(value=str(X_COUNT)),
            "y_count": tk.StringVar(value=str(Y_COUNT)),
            "iterations": tk.StringVar(value=str(ITERATIONS))
        }
        
        self.entries = {} 
        
        self.life = None
        self.real_component = self.imaginary_component = None
        self.iterations = ITERATIONS
        self.plot_equation = EQUATIONS[0]
        self.calculating = False
        self.index = 0
        
        self.create_menu()
        self.create_controls()
        self.create_figure()
        
        
    def create_menu(self):
        """
        Creates the menu bar for the application, including the File menu with options to open, close, save, and exit.
        """
        menu = tk.Menu(self.root)
        file_menu = tk.Menu(menu, tearoff=0)
        
        file_menu.add_command(label="Save", command=self.save_data)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.destroy)
        
        menu.add_cascade(label="File", menu=file_menu)
        
        help_menu = tk.Menu(menu, tearoff=0)
        help_menu.add_command(label="Instructions", command=self.show_instructions)
        help_menu.add_separator()
        help_menu.add_command(label="About", command=self.show_about)
        
        menu.add_cascade(label="Help", menu=help_menu)
        
        
        self.root.config(menu=menu)


    def create_controls(self) -> None:
        """
        Creates the control panel for the application, including domain settings, equation selection, calculation button, progress bar, and color map selection.
        """
        controls = tk.Frame(self.root)
        controls.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
        controls.columnconfigure(0, weight=1)
        
        # ! Domain Controls !
        domain = tk.LabelFrame(controls, text="Domain")
        domain.grid(row=0, column=0, sticky="ew", padx=5, pady=5)
        
        for column, heading in enumerate(("", "Low", "High", "Count")):
            tk.Label(domain, text=heading).grid(row=0, column=column, padx=3, pady=3)
        
        for row, (label, keys) in enumerate((("X-Horizontal", ("x_low", "x_high", "x_count")), ("Y-Vertical", ("y_low", "y_high", "y_count"))), start=1):
            tk.Label(domain, text=label).grid(row=row, column=0, sticky="w", padx=3, pady=3)
            
            for column, key in enumerate(keys, start=1):
                self.create_entry(domain, key, row, column)
                
        tk.Label(domain, text="Iterations").grid(row=3, column=0, sticky="w", padx=3, pady=3)
        self.create_entry(domain, "iterations", 3, 1, columnspan=3)
        
        # ! Equation Controls !
        equation = tk.LabelFrame(controls, text="Equation")
        equation.grid(row=1, column=0, sticky="ew", padx=5, pady=5)
        equation.columnconfigure(0, weight=1)
        
        ttk.Combobox(equation, textvariable=self.equation, values=EQUATIONS, state="readonly").grid(row=0, column=0, sticky="ew", padx=5, pady=5)
        
        # ! Calculation Button !
        self.calculate_button = tk.Button(equation, text="CALCULATE!", command=self.compute_iterations)
        self.calculate_button.grid(row=1, column=0, sticky="ew", padx=5, pady=3)
        
        # ! Progress Bar !
        self.progress = ttk.Progressbar(equation, orient="horizontal", length=200, mode="determinate")
        self.progress.grid(row=2, column=0, sticky="ew", padx=5, pady=5)
        
        # ! Color Controls !
        colors = tk.LabelFrame(controls, text="Colors Map")
        colors.grid(row=2, column=0, sticky="ew", padx=5, pady=5)
        combobox = ttk.Combobox(colors, textvariable=self.color_map, values=COLOR_MAPS, state="readonly")
        combobox.grid(row=0, column=0, sticky="ew", padx=5, pady=5)
        combobox.bind("<<ComboboxSelected>>", self.draw_plot)


    def create_entry(self, parent: tk.Widget, key: str, row: int, column: int, columnspan: int = 1) -> None:
        """
        Creates an entry widget with a placeholder and binds focus events to handle the placeholder behavior.
        
        Args:
            parent (tk.Widget): The parent widget in which the entry will be placed.
            key (str): The key associated with the entry, used to retrieve the default placeholder.
            row (int): The row position of the entry in the grid.
            column (int): The column position of the entry in the grid.
            columnspan (int): The number of columns the entry should span (default is 1).
        """
        entry = tk.Entry(parent, width=8, justify="right", foreground="gray")
        entry.insert(0, self.default_placeholder[key].get())
        entry.placeholder = True
        
        entry.grid(row=row, column=column, columnspan=columnspan, sticky="ew", padx=2, pady=2)
        
        entry.bind("<FocusIn>", self.clear_placeholder)
        entry.bind("<FocusOut>", self.restore_placeholder)
        
        
        self.entries[key] = entry
        

    def clear_placeholder(self, event: tk.Event) -> None:
        """
        Clears the placeholder text for the entry when it receives focus.
        
        Args:
            event (tk.Event): The focus in event triggered by the entry widget.
        """
        entry = event.widget
        
        if entry.placeholder:
            entry.delete(0, tk.END)
            entry.config(foreground="black")
            entry.placeholder = False


    def restore_placeholder(self, event: tk.Event) -> None:
        """
        Restores the placeholder text for the entry if it is empty.
        
        Args:
            event (tk.Event): The focus out event triggered by the entry widget.
        """
        entry = event.widget
        
        if not entry.get().strip():
            key = next(key for key, entry_widget in self.entries.items() if entry_widget == entry)
            
            entry.delete(0, tk.END)
            entry.insert(0, self.default_placeholder[key].get())
            entry.config(foreground="gray")
            entry.placeholder = True


    def entry_value(self, key: str) -> str:
        """
        Retrieves the value of the specified entry, returning the default placeholder if the entry is empty.
        
        Args:
            key (str): The key corresponding to the entry whose value is to be retrieved.

        Returns:
            str: The value of the entry, or the default placeholder if the entry is empty.
        """
        return self.entries[key].get().strip() or self.default_placeholder[key].get()


    def compute_iterations(self) -> None:
        """
        Computes the iterations for each point in the complex plane based on the specified equation and updates the life array accordingly.
        """
        real = np.linspace(float(self.entry_value("x_low")), float(self.entry_value("x_high")), int(self.entry_value("x_count")))
        imaginary = np.linspace(float(self.entry_value("y_low")), float(self.entry_value("y_high")), int(self.entry_value("y_count")))
        
        self.real_component = real
        self.imaginary_component = imaginary
        self.life = np.zeros((imaginary.size, real.size), dtype=int)
        
        self.iterations = int(self.entry_value("iterations"))
        
        self.plot_equation = self.equation.get()
        self.calculating = True
        self.calculate_button.config(state="disabled")
        
        self.index = 0
        self.progress["value"] = 0.0
        
        
        self.root.after(1, self.compute_life)


    def compute_life(self) -> None:
        """
        Computes the life array for the current column of the complex plane based on the specified equation.
        """
        seeds = self.real_component[self.index] + 1j * self.imaginary_component
        
        self.life[:, self.index] = orbit_life(seeds, self.iterations, self.plot_equation)
        
        self.index += 1
        self.progress["value"] = (self.index / self.real_component.size) * 100.0
        
        if self.index == self.real_component.size:
            self.root.after(1, self.draw_plot)
        else:
            self.root.after(1, self.compute_life)
        

    def create_figure(self) -> None:
        """
        Creates the figure and canvas for plotting the fractal and adds it to the Tkinter window.
        """
        self.figure = Figure(figsize=(5,4), dpi=100, layout="constrained")
        self.canvas = FigureCanvasTkAgg(self.figure, master=self.root)
        self.canvas.get_tk_widget().grid(row=0, column=1, sticky="nsew", padx=5, pady=5)
        
        
        self.draw_plot()


    def draw_plot(self, event=None) -> Figure:
        """
        Draws the current state of the fractal plot on the canvas.
        
        Args:
            event: Optional[tk.Event], the event that triggered the redraw (default is None).
        
        Returns:
            matplotlib.figure.Figure: The figure object representing the current state of the fractal plot.
        """
        if self.calculating:
            if self.index < self.real_component.size:
                return self.figure
            
            self.calculating = False
            self.calculate_button.config(state="normal")
            
        self.figure.clf()
        
        axes = self.figure.add_subplot(1, 1, 1)
        axes.set_aspect('equal')
        
        if self.life is None:
            axes.set_xlim(X_LOW, X_HIGH)
            axes.set_ylim(Y_LOW, Y_HIGH)
        else:
            image = axes.pcolormesh(self.real_component, self.imaginary_component, self.life, shading='auto', cmap=self.color_map.get(), vmin=0, vmax=self.iterations)
            self.figure.colorbar(image, ax=axes, label="Orbit Length, k [-]")
            
        axes.set_xticks([])
        axes.set_yticks([])
        
        self.canvas.draw()
        
        
        return self.figure


    def save_data(self):
        """
        Saves the current figure to a file.
        """
        filename = filedialog.asksaveasfilename(parent=self.root, defaultextension=".png", filetypes=[("PNG files", "*.png"), ("PDF document", "*.pdf"), ("SVG files", "*.svg"), ("All files", "*.*")])
        
        if not filename:
            return
        
        
        self.figure.savefig(filename)
        

    def show_instructions(self):
        """
        Displays instructions for using the application.
        """
        tk.messagebox.showinfo(parent=self.root, title="Instructions", 
                               message= "Enter domain bounds, sample counts, and maximum iterations.\n"
                                        "Choose an equation and click CALCULATE!\n"
                                        "Change color map or use File ➜ Save to export the figure.")


    def show_about(self):
        """
        Displays information about the application.
        """
        tk.messagebox.showinfo(parent=self.root, title="About", message="Mandelbrot & Julia Fractal Application\nDeveloped by Nicholas Heling")



# * MAIN *
# ? ================================================================ ?

def main():
    """
    Starts the Mandelbrot & Julia Fractal application by creating the main window and initializing the application.
    """
    root = tk.Tk()
    root.title("Mandelbrot & Julia Fractal")
    application = FractalApplication(root)
    root.mainloop()

        
        
# * EXECUTE *
# ? ================================================================ ?
if __name__ == "__main__":
    main()