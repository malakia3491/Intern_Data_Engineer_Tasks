import os
from pyspark.sql import SparkSession

def create_spark_session():
    os.environ["PYSPARK_PYTHON"] = "python"
    os.environ["SPARK_LOCAL_IP"] = "127.0.0.1"
    
    spark = SparkSession.builder \
        .appName("PySpark Test") \
        .config("spark.driver.host", "127.0.0.1") \
        .config("spark.driver.bindAddress", "127.0.0.1") \
        .getOrCreate()

    return spark