from datetime import datetime
from airflow.sdk import dag, task

@dag(
    schedule="@daily",
    start_date=datetime(2025, 12, 18),
    catchup=False,
    tags=["training", "taskflow"]
)
def taskflow_demo1():
    @task
    def extract():
        data = ["apple", "banana", "cherry"]
        return data
    
    @task
    def transform(data):
        transformed_data = [item.upper() for item in data]
        return transformed_data
    
    @task
    def load(data):
        for item in data:
            print(f"Loaded: {item}")
    
    load(transform(extract()))

taskflow_demo1()