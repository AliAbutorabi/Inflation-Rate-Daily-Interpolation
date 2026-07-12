import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.interpolate import CubicSpline

# ==========================
# Read seasonal growth data from Excel
# ==========================
excel_file = "Seasonal Inflation Rate.xlsx"

df = pd.read_excel(excel_file)

# Extract seasonal growth rates
seasonal_growth_rates = df["Seasonal Growth Rate"].values

# ==========================
# Number of days in each Gregorian quarter
# (Leap years are ignored)
# ==========================
quarter_days = {
    "Q1": 92,  # March, April, May
    "Q2": 92,  # June, July, August
    "Q3": 91,  # September, October, November
    "Q4": 90,  # December, January, February
}

# Calculate the starting day of each quarter
seasonal_times = [0]

for i in range(len(df) - 1):
    current_quarter = df.loc[i, "Quarter"]
    seasonal_times.append(seasonal_times[-1] + quarter_days[current_quarter])

seasonal_times = np.array(seasonal_times)

# Create a daily time axis
daily_times = np.arange(0, seasonal_times[-1] + 1)

# ==========================
# Perform cubic spline interpolation
# ==========================
cs = CubicSpline(seasonal_times, seasonal_growth_rates)

daily_growth_rates = cs(daily_times)

# ==========================
# Determine the corresponding year,
# quarter, and day within each quarter
# ==========================
years = []
quarters = []
day_in_quarter = []

quarter_index = 0

for day in daily_times:

    while quarter_index < len(df) - 1 and day >= seasonal_times[quarter_index + 1]:
        quarter_index += 1

    years.append(df.loc[quarter_index, "Year"])
    quarters.append(df.loc[quarter_index, "Quarter"])
    day_in_quarter.append(day - seasonal_times[quarter_index] + 1)

# ==========================
# Save daily interpolated data to Excel
# ==========================
daily_data = pd.DataFrame(
    {
        "Year": years,
        "Quarter": quarters,
        "Day in Quarter": day_in_quarter,
        "Daily Growth Rate": daily_growth_rates,
    }
)

daily_data.to_excel("Seasonal To Daily Spline Rate.xlsx", index=False)

print("Daily data has been saved successfully.")

# ==========================
# Plot seasonal and daily growth rates
# ==========================
plt.figure(figsize=(14, 6))

plt.plot(
    seasonal_times,
    seasonal_growth_rates,
    "o",
    markersize=7,
    label="Seasonal Growth Rate",
)

plt.plot(
    daily_times,
    daily_growth_rates,
    label="Daily Cubic Spline Interpolation",
)

plt.xlabel("Days")
plt.ylabel("Growth Rate")
plt.title("Seasonal To Daily Economic Growth Rate Using Cubic Spline Interpolation")
plt.grid(True)
plt.legend()
plt.savefig(
    "Seasonal To Daily Spline Rate.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()
