from pyspark.sql import SparkSession


def create_spark_session():
    return (
        SparkSession.builder
        .appName("StardustSignals")
        .master("local[*]")
        .getOrCreate()
    )


if __name__ == "__main__":
    spark = create_spark_session()

    print(f"Spark version: {spark.version}")

    spark.range(5).show()

    spark.stop()