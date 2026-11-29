from airflow.sdk import dag, task
from pendulum import datetime 

@dag(
    dag_id="first_schudel_dag",
    start_date= datetime (year=2026, month=11 , day=29 ,tz='America/Halifax'),
    schedule='@daily',
    is_paused_upon_creation =False 
)
def first_schudel_dag():

    @task
    def first_task():
        print("this is the first task")

    @task
    def second_task():
        print("this is the second task")

    @task
    def third_task():
        print("this is the third task")
         
          # Call the tasks
    first = first_task()
    second = second_task()
    third = third_task()

    # Define task dependencies
    first >> second >> third

first_schudel_dag()