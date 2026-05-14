# Surface Visualizer and Volume Calculator

This Python tool allows users to visualize a 3D surface $z = f(x, y)$ over a specific 2D region $D$ and calculate the volume of the solid bounded by that surface and the $xy$-plane.

## Features

* **Dynamic Function Entry**: Input custom mathematical expressions for the surface $f(x, y)$ and boundary curves $g(x)$ and $h(x)$.
* **3D Visualization**: Renders the surface only within the bounds defined by $a \le x \le b$ and $g(x) \le y \le h(x)$.
* **Symbolic Integration**: Uses `SymPy` to calculate the exact volume of the cylinder-like solid.
* **Boundary Plotting**: Highlights the boundary curves $y = g(x)$ and $y = h(x)$ on the $xy$-plane.

## Requirements

The program requires Python 3.x and the following libraries:

* **NumPy**: For numerical grid generation and array manipulations.
* **Matplotlib**: For 3D plotting and visualization.
* **SymPy**: For symbolic mathematics, parsing user input, and performing integration.
* **PyQt5**: Used as the GUI backend for interactive plots.

## Installation

To install all necessary dependencies, use the provided `requirements.txt` file. Run the following command in your terminal:

```bash
pip install -r requirements.txt