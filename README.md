# Inflation Rate Daily Interpolation

## Overview

This project contains a company's inflation growth rate data, recorded on a monthly and quarterly basis.
The primary goal is to calculate the daily inflation growth rate for the periods between these monthly or seasonal data points.

<table align="center">
  <tr>
    <td align="center">
      <img src="Seasonal To Daily Linear Rate.png" width="100%"><br>
      <b>Figure 1:</b> Seasonal To Daily Linear Interpolating
    </td>
    <td align="center">
      <img src="Seasonal To Daily Spline Rate.png" width="100%"><br>
      <b>Figure 2:</b> Seasonal To Daily Cubic Spline Interpolating
    </td>
  </tr>
</table>

We have two types of input data, both stored in Excel files:

- Monthly inflation growth rate
- Seasonal inflation growth rate

The project implements two interpolation methods to calculate the daily rates:

1.  **Linear Interpolation**
2.  **Cubic Spline Interpolation**

### Python Scripts

- `monthly_to_daily_linear.py`: Calculates daily inflation rates from monthly data using linear interpolation.
- `monthly_to_daily_spline.py`: Calculates daily inflation rates from monthly data using cubic spline interpolation.
- `seasonal_to_daily_linear.py`: Calculates daily inflation rates from seasonal data using linear interpolation.
- `seasonal_to_daily_spline.py`: Calculates daily inflation rates from seasonal data using cubic spline interpolation.

Each script saves its results in a separate Excel file and generates a PNG plot. The plot visualizes the algorithm by showing the interpolated daily data (line) generated between the original data points (circles). All output files are saved in the project's root directory.

## Project Structure

```
Monthly Inflation Rate.xlsx
Monthly To Daily Linear Rate.png
Monthly To Daily Linear Rate.xlsx
Monthly To Daily Spline Rate.png
Monthly To Daily Spline Rate.xlsx
monthly_to_daily_linear.py
monthly_to_daily_spline.py
requirements.txt
Seasonal Inflation Rate.xlsx
Seasonal To Daily Linear Rate.png
Seasonal To Daily Linear Rate.xlsx
Seasonal To Daily Spline Rate.png
Seasonal To Daily Spline Rate.xlsx
seasonal_to_daily_linear.py
seasonal_to_daily_spline.py
```

## Usage

### Clone The Repository

```bash
clone https://github.com/AliAbutorabi/Inflation-Rate-Daily-Interpolation.git
cd Inflation-Rate-Daily-Interpolation
```

### Setting Up a Virtual Environment

**Create the virtual environment:**

```bash
python -m venv venv
```

**Activate the virtual environment:**

- On Windows:
  ```bash
  venv\Scripts\activate
  ```
- On macOS/Linux:
  ```bash
  source venv/bin/activate
  ```

### Installing The Dependencies

```bash
pip install -r requirements.txt
```

### Place your input data files

(`Monthly Inflation Rate.xlsx` and `Seasonal Inflation Rate.xlsx`) in the same directory with same columns as the scripts.

### Run any of the Python scripts to perform the interpolation. For example:

```bash
python monthly_to_daily_linear.py
```

The script will generate an output Excel file containing the interpolated daily rates and a PNG image showing the interpolation plot.

## Difference Between Linear and Cubic Spline Interpolation

Spline interpolation is a mathematical and numerical technique used to approximate and fill in data points, creating smooth curves between them. This method is widely used in graphic design, 3D modeling, and data analysis.

### What is a Spline?

Splines are piecewise-defined polynomial functions. Instead of using a single function for the entire domain, different polynomials are used for each section of the data. This allows for curves with desirable properties, such as continuity and derivative continuity, between segments.

### Linear Interpolation

This method approximates new points by using a linear function between each adjacent pair of known points. Given two points (x1, y1) and (x2, y2), the linear equation between them is:

$$
y = y_1 + \frac{(y_2 - y_1)}{(x_2 - x_1)} \cdot (x - x_1)
$$

This method is simple and fast but can produce sharp, non-smooth curves.

### Cubic Spline Interpolation

Cubic interpolation uses third-degree (cubic) polynomials to interpolate between points. This method considers a sequence of adjacent points to construct a piecewise curve. The resulting curves are smoother and more continuous than those from linear interpolation.

### Key Differences

1.  **Smoothness and Continuity**: Cubic interpolation produces significantly smoother, more natural-looking curves than linear interpolation.
2.  **Number of Points Used**: A cubic spline typically uses four neighboring points to calculate the curve between two points, while linear interpolation only considers the two immediate points.
3.  **Computational Complexity**: Cubic interpolation involves more complex calculations and equation solving compared to linear interpolation.
4.  **Application**: Cubic interpolation is preferred in applications requiring smooth and highly accurate functions, such as computer graphics and scientific analysis. Linear interpolation is suitable for quick, simple analyses and straightforward approximations.

In summary, the choice between these two methods depends on the specific requirements and characteristics of the data.

---

_Authored by Ali Abutorabi_
