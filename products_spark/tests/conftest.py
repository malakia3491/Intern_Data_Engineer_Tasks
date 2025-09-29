import pytest
from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, StringType, IntegerType

from src.connection import create_spark_session

@pytest.fixture(scope="session")
def spark() -> SparkSession:
    return create_spark_session()

@pytest.fixture
def products_schema():
    products_schema = StructType([
        StructField("id", IntegerType(), True),
        StructField("name", StringType(), True)
    ])
    return products_schema

@pytest.fixture
def categories_schema():
    categories_schema = StructType([
        StructField("id", IntegerType(), True),
        StructField("name", StringType(), True)
    ])
    return categories_schema

@pytest.fixture
def product_categories_schema():
    product_categories_schema = StructType([
        StructField("product_id", IntegerType(), True),
        StructField("category_id", IntegerType(), True)
    ])
    return product_categories_schema

@pytest.fixture(autouse=True)
def no_spark_stop(request, spark):
    """Предотвращает случайную остановку Spark во время тестов"""
    yield