# supermarket_pipeline
Build a reliable pipeline that ingests the Kaggle “Supermarket Sales” dataset
# Supermarket Sales Pipeline

This project builds a small data pipeline using the **Supermarket Sales dataset** from Kaggle.  
It extracts the data, transforms it into a star schema (dimensions + fact), loads it into a SQLite database,  
and generates an analytical report with SQL window functions.

## How to Run

1. **Install dependencies**  
   ```bash
   uv sync
   ```
2. **Set Kaggle credentials**

create a .env file with:
 ```bash
   KAGGLE_USERNAME=your_username
   KAGGLE_KEY=your_key
   ```
3. 	**Run the pipeline**

 ```bash
   uv run python src/run_pipeline.py
   ```

4. **Cloud Proposal**

In GCP this pipeline can be deployed as:
	- Cloud Scheduler → Cloud Function → GCS (Raw)
	- Dataflow/Dataproc → GCS (Staging) + BigQuery
	- Looker Studio for dashboards