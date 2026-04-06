import pandas as pd
from google.cloud import bigquery

GCP_PROJECT_NAME="bem---beli-emas-murni"

class BQClient:
    def __init__(self):
        self.bqClient = bigquery.Client(project=GCP_PROJECT_NAME)

    def query(self, sql: str) -> pd.DataFrame:
        job_config = bigquery.QueryJobConfig(use_query_cache=True, priority=bigquery.QueryPriority.BATCH)
        queryJob = self.bqClient.query(sql, job_config)
        df = queryJob.to_dataframe()  # Wait for the job to complete.
        return df