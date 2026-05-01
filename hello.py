from dagster import op, job, Definitions


@op
def hello_op():
    print("✅ Dagster is working!")


@job
def hello_job():
    hello_op()


defs = Definitions(
    jobs=[hello_job],
)
