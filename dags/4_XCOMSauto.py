from airflow.sdk import dag, task

@dag(
    dag_id="xcoms_dag_auto",
)
def xcoms_dag_auto():

    @task
    def first_task():
        print("extracting data..this is the first task")
        fetched_data ={"data":[1,2,3,4,5]}
        return fetched_data

    @task
    def second_task(data:dict):
        fetched_data = data['data']
        transformed_data = fetched_data
        transformed_data_dict ={"ransf_data":transformed_data}
        return transformed_data_dict
        print("transforming data..this is the second task")

    @task
    def third_task(data:dict):
        load_data=data 
        return load_data
        print("this is the third task")
         
          # Call the tasks
    first = first_task()
    second = second_task(first)
    third = third_task(second)

    # Define task dependencies

xcoms_dag_auto()