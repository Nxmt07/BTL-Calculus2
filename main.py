import numpy as np
import matplotlib
matplotlib.use('Qt5Agg')
import matplotlib.pyplot as plt
from sympy import symbols, lambdify, integrate, sympify

def solve_surface_and_volume():
    x, y = symbols('x y')
    
    while True:
        try:
            print("##Basic Arithmetic : Addition (+), Subtraction (−), Multiplication (*), Division (/), Exponents (**)")
            print("##Commmon Functions: Square Root (sqrt()), Sine / Cosine (sin(),cos()), Exponential (exp()), Natural Log (log()),")
            print()
            print("\n--- New Calculation ---")
            print("Enter functions using 'x' and 'y' (e.g., x**2 + y**2)")
            f_str = input("f(x, y) = ")
            g_str = input("g(x) = ")
            h_str = input("h(x) = ")
            a_val = float(input("Enter constant a: "))
            b_val = float(input("Enter constant b: "))

            f_sym = sympify(f_str)
            g_sym = sympify(g_str)
            h_sym = sympify(h_str)

            if h_sym.has(y) or g_sym.has(y):
                print("\n[Error]: g(x) and h(x) must be functions of 'x' only. They cannot contain 'y'.")
                continue

            volume_expr = integrate(f_sym, (y, g_sym, h_sym), (x, a_val, b_val))
            
            volume_float = float(volume_expr.evalf())
            print(f"\nCalculated Volume: {volume_float:.4f}")

            f_func = lambdify((x, y), f_sym, 'numpy')
            g_func = lambdify(x, g_sym, 'numpy')
            h_func = lambdify(x, h_sym, 'numpy')

            # 5. Create Grid
            x_vals = np.linspace(a_val, b_val, 100)
            
            # Use np.broadcast_to to ensure constants (like '0') become arrays
            y_g = np.broadcast_to(g_func(x_vals), x_vals.shape)
            y_h = np.broadcast_to(h_func(x_vals), x_vals.shape)
            
            y_min = np.min([np.min(y_g), np.min(y_h)])
            y_max = np.max([np.max(y_g), np.max(y_h)])
            y_vals = np.linspace(y_min, y_max, 100)
            
            X, Y = np.meshgrid(x_vals, y_vals)
            Z = f_func(X, Y)

            # 6. Apply Boundary Mask
            mask = (Y >= g_func(X)) & (Y <= h_func(X))
            Z_masked = np.where(mask, Z, np.nan)

            # 7. 3D Plotting
            fig = plt.figure(figsize=(10, 7))
            ax = fig.add_subplot(111, projection='3d')
            surf = ax.plot_surface(X, Y, Z_masked, cmap='viridis', edgecolor='none', alpha=0.8)
            
            ax.plot(x_vals, y_g, 0, 'r--', label=f'y={g_str}')
            ax.plot(x_vals, y_h, 0, 'b--', label=f'y={h_str}')

            ax.set_xlabel('X')
            ax.set_ylabel('Y')
            ax.set_zlabel('Z')
            ax.set_title(f'Surface $z = {f_str}$')
            fig.colorbar(surf, ax=ax, shrink=0.5, aspect=5)
            # Add the volume as text at the bottom of the figure
            plt.figtext(0.5, 0.01, f"Calculated Volume: {float(volume_expr.evalf()):.4f}", 
                        ha="center", fontsize=12, bbox={"facecolor":"orange", "alpha":0.2, "pad":5})
            plt.legend()
            plt.show()
            
            # Ask if user wants to continue or exit
            choice = input("\nCalculation successful. Do another? (y/n): ").lower()
            if choice != 'y':
                break

        except Exception as e:
            print(f"\n[Invalid Input/Error]: {e}")
            print("Please try again with valid mathematical expressions.")

if __name__ == "__main__":
    solve_surface_and_volume()