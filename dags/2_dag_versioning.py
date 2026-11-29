from airflow.sdk import dag, task

@dag(
    dag_id="versioned_dag",
)
def versioned_dag():

    @task
    def first_task():
        print("this is the first task")

    @task
    def second_task():
        print("this is the second task")

    @task
    def third_task():
        print("this is the third task")

    @task
    def version_task():
        print("this is the version task")
            
         
          # Call the tasks 
    first = first_task()
    second = second_task()
    third = third_task()
    version =version_task ()

    # Define task dependencies
    first >> second >> third >>version

versioned_dag()