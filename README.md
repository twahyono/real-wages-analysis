### Real wage growth; 2020-2024

Did workers' purchasing power actually grow between 2020 and 2024?

The data is illustrative

### How to run
1. Create a virtual environment and install Jupyter:
   ```
   python -m venv .venv
   .venv\Scripts\activate        # macOS/Linux: source .venv/bin/activate
   pip install -r requirements.txt
   ```
2. Start Jupyter from the repo root: `jupyter notebook` (or open the notebook in VS Code)
3. Open `notebooks/real_wages.ipynb` and Run All

The notebook imports `src/econ_utils.py` automatically, so you don't need to copy any files or use Google Drive.


### Conclusion

Yes. In this illustrative data, workers' purchasing power grew between 2020 and 2024.

| | 2020 | 2024 | Total change | CAGR |
|---|---|---|---|---|
| Nominal wage (monthly, thousands) | 3,000 | 3,700 | +23.3% | 5.38% |
| CPI (2020 = 100) | 100 | 113 | +13.0% | 3.10% |
| Real wage (2020 prices) | 3,000 | 3,274 | +9.1% | 2.21% |

Nominal wages grew faster than prices, so the real wage rose by 9.1% in total, or 2.21% a year. It rose in every single year, not just over the period as a whole.
