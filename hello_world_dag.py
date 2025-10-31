from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
import logging

# Default arguments for the DAG
default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1),
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

# Define the DAG
dag = DAG(
    'hello_world_dag',
    default_args=default_args,
    description='A simple Hello World DAG - Feature Branch Version',
    schedule='0 0 * * *',  # Daily at midnight
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=['example', 'hello-world'],
)

# Function to print hello world
def print_hello_world():
    """Function to print Hello World to the logs"""
    message = "Hello World from Airflow DAG!"
    logging.info(message)
    print(message)
    return message

# Create the task
print_hello = PythonOperator(
    task_id='print_hello',
    python_callable=print_hello_world,
    dag=dag,
)

# Set task dependencies (in this case, there's only one task)
print_hello
