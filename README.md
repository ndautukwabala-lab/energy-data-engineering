# Energy Data Engineering

**[Open the interactive dashboard](https://ndautukwabala-lab.github.io/africa-infrastructure-intelligence/projects/energy-data-engineering/)** · A live browser demo.

A Python-to-SQLite prototype for exploring monthly U.S. electric power operational data from the [U.S. Energy Information Administration](https://www.eia.gov/opendata/). The ETL prototype and forecasting notebook are separate stages; the repository is not a production pipeline.

## Run the ETL locally

1. Install the Python requirements with `python -m pip install -r requirements.txt`.
2. Set `EIA_API_KEY` in your shell through your usual secret-management process; do not add it to the code or commit it.
3. From the repository root, run:

   ```bash
   cd energy-etl-pipeline
   python extract.py
   python transform.py
   python validate.py
   python load.py
   ```

The extractor requests **one page of up to 5,000 rows**. The transform preserves the source measures, the validation script reports missing values and duplicates, and the loader reads the cleaned CSV into SQLite and reconciles its row count. The validation report is diagnostic, not a pass/fail data contract. Cloud deployment and dashboards are not included.

## Forecasting: prototype only

The existing notebook is a Prophet sketch, not a validated ARIMA/Prophet comparison. The API response can include several geography, sector and fuel series for the same month. Filter to one clearly defined series and confirm its units before fitting. The next useful milestone is to compare forecasts against a seasonal-naïve baseline with rolling-origin backtests and report the corresponding errors. Do not interpret the API's `cost` field as a retail or wholesale electricity price without validating the underlying series definition.

Maintained by Kwabala Ndautu.
