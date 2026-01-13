# Gradient Descent Extremum Search

A Python implementation of the gradient descent method for finding all local minima and maxima of a continuous multivariable function.

## Problem

Find all local extrema of the function:

```
f(x,y) = y - cos(x + 2y) + sin(x - 3y)
Domain: x ∈ [-5, 5], y ∈ [-2, 2]
```

## Method

The algorithm uses a modified gradient descent approach with normalized gradient vectors. To find both minima and maxima, the function is searched twice: once as f(x,y) for minima, and once as -f(x,y) for maxima. A grid of uniformly distributed starting points ensures comprehensive coverage of the domain, with duplicate results filtered using tolerance-based comparison.

## Files

- **Tinklas.py** - Generates uniform grid of initial points across the domain
- **NefiltuotiLokEkstremMinimumTaskai.py** - Finds all extrema without filtering duplicates
- **FiltruotiLokEkstremMinimumTaskai.py** - Finds extrema with duplicate filtering (recommended)
- **plotting.py** - Visualizes single extremum search on 3D surface
- **plottingFiltruoti.py** - Visualizes all filtered extrema on 3D surface

## Requirements

```bash
numpy
sympy
matplotlib
```

## Installation

```bash
pip install numpy sympy matplotlib
```

## Usage

Run the filtered version for final results:

```bash
python FiltruotiLokEkstremMinimumTaskai.py
```

Visualize all extrema on the function surface:

```bash
python plottingFiltruoti.py
```

## Results

The algorithm identifies:
- **3 local minima** ranging from f(x,y) ≈ -2.98 to -0.47
- **3 local maxima** ranging from f(x,y) ≈ 1.10 to 3.61

Blue points represent minima, red points represent maxima on the 3D visualization.

## Parameters

Key adjustable parameters in the code:
- `a, b` - Grid dimensions (default: 5×5 = 25 starting points)
- `eps` - Convergence tolerance (default: 1e-8)
- `stp_d` - Step size reduction factor (default: 3/4)
- `iterMax` - Maximum iterations (default: 200)

## Algorithm Overview

1. **Grid Generation**: Create uniform grid of starting points
2. **Gradient Descent**: From each starting point, follow negative gradient direction
3. **Step Adjustment**: Reduce step size when function value increases
4. **Convergence Check**: Stop when gradient magnitude < ε or max iterations reached
5. **Duplicate Filtering**: Remove similar extrema based on function value tolerance

## Academic Context

This implementation was developed as part of a numerical methods course at Kaunas University of Technology (KTU).

## License

This project is available for educational purposes.
