import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.interpolate import interp1d

# ==========================
# Read monthly inflation data from Excel
# ==========================
excel_file = "Monthly Inflation Rate.xlsx"

df = pd.read_excel(excel_file)

# Convert inflation values to numeric
df["Inflation Rate (%)"] = (
    df["Inflation Rate (%)"]
    .astype(str)
    .str.replace("/", ".", regex=False)
    .astype(float)
)

# Extract monthly inflation rates
monthly_inflation_rates = df["Inflation Rate (%)"].values

# ==========================
# Number of days in each Gregorian month
# (Leap years are ignored)
# ==========================
month_days = {
    "January": 31,
    "February": 28,
    "March": 31,
    "April": 30,
    "May": 31,
    "June": 30,
    "July": 31,
    "August": 31,
    "September": 30,
    "October": 31,
    "November": 30,
    "December": 31,
}

# Calculate the starting day of each month
monthly_times = [0]

for i in range(len(df) - 1):
    current_month = df.loc[i, "Month"]
    monthly_times.append(monthly_times[-1] + month_days[current_month])

monthly_times = np.array(monthly_times)

# Create a daily time axis
daily_times = np.arange(0, monthly_times[-1] + 1)

# ==========================
# Perform linear interpolation
# ==========================
linear_interp = interp1d(monthly_times, monthly_inflation_rates, kind="linear")

daily_inflation_rates = linear_interp(daily_times)

# ==========================
# Determine the corresponding year,
# month, and day within each month
# ==========================
years = []
months = []
day_in_month = []

month_index = 0

for day in daily_times:

    while month_index < len(df) - 1 and day >= monthly_times[month_index + 1]:
        month_index += 1

    years.append(df.loc[month_index, "Year"])
    months.append(df.loc[month_index, "Month"])
    day_in_month.append(day - monthly_times[month_index] + 1)

# ==========================
# Save daily interpolated data to Excel
# ==========================
daily_data = pd.DataFrame(
    {
        "Year": years,
        "Month": months,
        "Day in Month": day_in_month,
        "Daily Inflation Rate (%)": daily_inflation_rates,
    }
)

daily_data.to_excel("Monthly To Daily Linear Rate.xlsx", index=False)

print("Daily data has been saved successfully.")

# ==========================
# Plot monthly and daily inflation rates
# ==========================
plt.figure(figsize=(14, 6))

plt.plot(
    monthly_times,
    monthly_inflation_rates,
    "o",
    markersize=7,
    label="Monthly Inflation Rate",
)

plt.plot(
    daily_times, daily_inflation_rates, label="Daily Linear Interpolation"
)

plt.xlabel("Days")
plt.ylabel("Inflation Rate (%)")
plt.title("Monthly To Daily Inflation Rate Using Linear Interpolation")
plt.grid(True)
plt.legend()
plt.savefig(
    "Monthly To Daily Linear Rate.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()
