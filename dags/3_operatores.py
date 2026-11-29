from airflow.sdk import dag, task
from airflow.providers.standard.operators.bash import BashOperator

@dag(
    dag_id="operators_dag",
)
def operators_dag():

    @task
    def first_task():
        print("this is the first task")

    @task
    def second_task():
        print("this is the second task")

    @task.bash
    def bash_task_modern():
        return"echo https://airflow.apache.org/" 

    bash_task_oldschool = BashOperator(
    task_id="bash_task_oldschool",
    bash_command="echo https://airflow.apache.org/",
)
         
          # Call the tasks
    first = first_task()
    second = second_task()
    bash_modern= bash_task_modern()
    bash_oldschool=bash_task_oldschool

    # Define task dependencies
    first >> second >> bash_modern >> bash_oldschool

operators_dag()