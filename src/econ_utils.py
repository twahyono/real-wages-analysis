"""Small toolkit of economic helper functions."""
from google.colab import drive
drive.mount('/content/drive', force_remount=True)

def cagr(start, end, years=1):
    """Compound annual growth rate."""
    return (end / start) ** (1 / years) - 1

def real_value(nominal, *, cpi, base_cpi=100):
    """Convert a nominal value to real terms."""
    return nominal * base_cpi / cpi

def average_growth(*values):
    """growth = []
    for index, val in enumerate(values):
      if index > 0:
        growth.append((val - values[index-1]) / values[index-1])

    # Format each active growth element as percentage (rounded to integer %)
    growth_strings = [f"{g * 100:.0f}%" for g in growth]
    percentages_joined = ", ".join(growth_strings)

    # Calculate the average growth
    avg_growth = sum(growth) / len(growth) if growth else 0.0

    return avg_growth
    """
    """Average year-over-year growth rate of a series."""
    if len(values) < 2:
        raise ValueError("Need at least two values to compute growth")
    # zip pairs each value with the next: (100, 120), (120, 108)
    rates = [(curr - prev) / prev for prev, curr in zip(values, values[1:])]
    return sum(rates) / len(rates)

# Code inside this block runs ONLY when the file is executed directly
# (python econ_utils.py), NOT when it's imported. Useful for quick self-tests.
if __name__ == "__main__":
    print(cagr(100, 121, 2))
