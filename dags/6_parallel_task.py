from airflow.sdk import dag, task


@dag(
    dag_id="parallel_dag",
)
def parallel_dag():

    @task
    def extract_task():
        print("Extracting data...")

        extracted_data_dict = {
            "api_extracted_data": [1, 2, 3],
            "db_extracted_data": [4, 5, 6],
            "s3_extracted_data": [7, 8, 9]
        }

        return extracted_data_dict

    @task
    def transform_data_api(data):
        api_data = data["api_extracted_data"]
        print(f"Transforming API data: {api_data}")

        return [i * 10 for i in api_data]

    @task
    def transform_data_db(data):
        db_data = data["db_extracted_data"]
        print(f"Transforming DB data: {db_data}")

        return [i * 100 for i in db_data]

    @task
    def transform_data_s3(data):
        s3_data = data["s3_extracted_data"]
        print(f"Transforming S3 data: {s3_data}")

        return [i * 1000 for i in s3_data]

    @task.bash
    def load_task(api_data, db_data, s3_data):

        return (
            f"echo 'Loaded data: "
            f"API={api_data}, "
            f"DB={db_data}, "
            f"S3={s3_data}'"
        )

    # Extract
    extracted = extract_task()

    # Parallel transformations
    api = transform_data_api(extracted)
    db = transform_data_db(extracted)
    s3 = transform_data_s3(extracted)

    # Load after all transformations
    load_task(api, db, s3)


parallel_dag()
