# Surface Visualizer and Volume Calculator for HCMUT Assignment

This Python tool allows users to visualize a 3D surface $z = f(x, y)$ over a specific 2D region $D$ and calculate the volume of the solid bounded by that surface and the $xy$-plane.

## Installation

1. Install the necessary dependencies
```bash
pip install -r requirements.txt
```

2. Open the python main.py file
```bash
python main.py
```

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
* **Python**: Version 3.1x.x

## Usages
When prompted by the program, use the following syntax to enter your functions:


| Category | Operation / Function | Python Input | Example |
| :--- | :--- | :--- | :--- |
| **Arithmetic** | Addition (+) | `+` | `x + y` |
| | Subtraction (-) | `-` | `x - y` |
| | Multiplication (×) | `*` | `2 * x * y` |
| | Division (÷) | `/` | `x / 2` |
| | Exponents ($x^n$) | `**` | `x**2` (for $x^2$) |
| **Functions** | Square Root ($\sqrt{x}$) | `sqrt()` | `sqrt(1 - x**2)` |
| | Sine / Cosine | `sin()`, `cos()` | `sin(x) + cos(y)` |
| | Exponential ($e^x$) | `exp()` | `exp(x)` |
| | Natural Log ($\ln x$) | `log()` | `log(x)` |
| **Constants** | Constant ($\pi$) | `pi` | `pi * x**2` |