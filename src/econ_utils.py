"""Small toolkit of economic helper functions."""

def cagr(start, end, years=1):
    """Compound annual growth rate."""
    return (end / start) ** (1 / years) - 1

def real_value(nominal, *, cpi, base_cpi=100):
    """Convert a nominal value to real terms."""
    return nominal * base_cpi / cpi

def average_growth(*values):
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
