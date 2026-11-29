from airflow.sdk import dag, task

@dag(
    dag_id="xcoms_dag_kwargs",
)
def xcoms_dag_kwargs():

    @task
    def first_task(**kwargs):

        ti = kwargs['ti']
        print("extracting data..this is the first task")
        fetched_data ={"data":[1,2,3,4,5]}
        ti.xcom_push(key='return_result',value=fetched_data)

    @task
    def second_task(**kwargs):
        ti = kwargs['ti']

        fetched_data = ti.xcom_pull(task_ids='first_task',key='return_result',)['data']
        print("transforming data..this is the second task")
        transformed_data = fetched_data*2
        transformed_data_dict ={"ransf_data":transformed_data}
        ti.xcom_push(key='return_result',value=transformed_data_dict)

    @task
    def third_task(**kwargs):
        ti =kwargs['ti']
        load_data = ti.xcom_pull(task_ids='second_task',key='return_result')
        return load_data
         
          # Call the tasks
    first = first_task()
    second = second_task()
    third = third_task()

    # Define task dependencies
    first >> second >> third

xcoms_dag_kwargs()