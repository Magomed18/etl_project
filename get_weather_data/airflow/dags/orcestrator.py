from airflow import DAG
from airflow.operators.python import PythonOperator
import sys
from datetime import datetime, timedelta
from airflow.providers.docker.operators.docker import DockerOperator
from docker.types import Mount

sys.path.append('/opt/airflow/api')

def safe_main_callable():
    from insert_data import main
    return main() 

default_args = {
    'description':'A DAG to orches trate data',
    'start_date':datetime(2026, 1, 7),
    'catchup':False
}

dag = DAG(
    dag_id = 'dbt_orchestrator',
    default_args = default_args,
    schedule = timedelta(minutes=1)
)

with dag:
    task1 = PythonOperator(
        task_id = 'ingest_data_task',
        python_callable = safe_main_callable
    ),
    
    task2 = DockerOperator(
        task_id='transform_data_task',
        image='ghcr.io/dbt-labs/dbt-postgres:1.9.latest',
        command='run',
        working_dir='/usr/app',
        mounts=[

            Mount(
                source='/home/mataev/repo/get_weather_data/dbt/my_project',
                target='/usr/app',
                type='bind'
            ),
            Mount(
                source='/home/mataev/repo/get_weather_data/dbt/profiles.yml',
                target='/root/.dbt/profiles.yml',
                type='bind'
            ),
        ],
    network_mode='get_weather_data_my-network',
    docker_url='unix://var/run/docker.sock',
    auto_remove='success'
)

task1 >> task2