ISO-NE Energy Market Analysis
-----------------------------

This project analyzes ISO New England’s Day-Ahead (DA) and Real-Time (RT) energy market offer data. It covers data ingestion, cleaning, collation, and exploratory analysis to support research on market dynamics, bidding behavior, and generation economics.


Project Structure
-----------------

iso-ne-energy-analysis/

├─ data/

│  ├─ raw/         # Original CSV datasets

│  └─ processed/   # Cleaned and transformed data

├─ notebooks/      # Jupyter notebooks for analysis

├─ src/            # Reusable scripts (cleaning, collation, etc.)

├─ docs/           # Documentation and notes

├─ environment.yml # Conda environment for reproducibility

└─ README.md       # Project overview


Setup Instructions
------------------

1. Clone the repository:
git clone https://github.com/bharathsyamala/iso-ne-energy-analysis.git
cd iso-ne-energy-analysis

2. Create and activate the environment:
conda env create -f environment.yml
conda activate iso_ne_energy

3. Launch JupyterLab:
jupyter lab


Tools
-----

- Python (Pandas, NumPy, Plotly)

- JupyterLab for interactive analysis


Data Source
-----------

Public ISO-NE data: 
- Day-Ahead Energy Offer Data: https://www.iso-ne.com/isoexpress/web/reports/pricing/-/tree/day-ahead-energy-offer-data
- Real-Time Energy Offer Data: https://www.iso-ne.com/isoexpress/web/reports/pricing/-/tree/real-time-energy-offer-data
