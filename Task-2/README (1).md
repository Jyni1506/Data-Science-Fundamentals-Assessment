# Supply Chain Data Analysis

Data manipulation, visualization and basic analysis of a 100-SKU supply chain dataset using Python.

## Files
| File | Contents |
|---|---|
| `supply_chain_data.csv` | Dataset: 100 rows, 24 columns |
| `Data_Manipulation.ipynb` | Inspection, cleaning checks, filtering, sorting, grouping |
| `Data Visualization.ipynb` | Bar, pie, histogram, box, scatter and heatmap charts |
| `Basic analysis.ipynb` | Statistics; product, supplier, inventory and shipping analysis |

## Requirements
Python 3, Jupyter, pandas, numpy, matplotlib, seaborn

## How to run
1. Install: `pip install jupyter pandas numpy matplotlib seaborn`
2. Keep the CSV in the same folder as the notebooks.
3. Run `jupyter notebook`, open a notebook and choose Run All.

## Key findings
- No missing values or duplicate rows.
- Skincare leads in revenue (241,628) and units sold (20,731).
- Supplier 1 has the lowest average defect rate (1.80%).
- 27 SKUs have fewer than 20 units in stock.
- Road is the fastest transport mode; sea is the cheapest.

## Known issues
- `df.info` and `df.describe` need parentheses to run as methods.
- The inventory `.agg(...)` call is split across lines, so no table is produced.
- The summary-statistics cell displays only its last result.
