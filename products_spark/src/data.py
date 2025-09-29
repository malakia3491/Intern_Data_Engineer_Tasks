from typing import Tuple
from pyspark.sql import DataFrame, SparkSession
from pyspark.sql.functions import col, lit

def product_category_pairs(
    products_df: DataFrame,
    categories_df: DataFrame,
    product_categories_df: DataFrame
) -> DataFrame:
    
    if products_df.isEmpty():
        return products_df.select(
            lit("").alias("product_name"), 
            lit("").alias("category_name")
        ).filter(col("product_name") != "")
    
    products_df = products_df.distinct()
    categories_df = categories_df.distinct()
    product_categories_df = product_categories_df.distinct()
    
    p = products_df.select(col("id").alias("product_id"), col("name").alias("product_name"))
    c = categories_df.select(col("id").alias("category_id"), col("name").alias("category_name"))
    pc = product_categories_df.select(col("product_id"), col("category_id"))

    joined = p.join(pc, on="product_id", how="left") \
              .join(c, on="category_id", how="left") \
              .select("product_name", "category_name").sort(['product_name', 'category_name'])

    return joined

def generate_sample_data(spark: SparkSession) -> Tuple[DataFrame, DataFrame, DataFrame]:
    products = [
        (1, "Apple"),
        (2, "Banana"),
        (3, "Carrot"),
        (4, "Durian"),      
        (5, "Eggplant"),
        (6, "Fig"),
        (7, "Honeydew"),
    ]

    categories = [
        (10, "Fruit"),
        (20, "Vegetable"),
        (30, "Tropical"),
        (40, "Nightshade"),
        (50, "EmptyCategory")
    ]

    product_categories = [
        (1, 10), 
        (1, 30),  
        (2, 10), 
        (3, 20), 
        (5, 40), 
        (6, 10), 
        (7, 999),
    ]

    prod_df = spark.createDataFrame(products, schema=["id", "name"])
    cat_df = spark.createDataFrame(categories, schema=["id", "name"])
    pc_df = spark.createDataFrame(product_categories, schema=["product_id", "category_id"])

    return prod_df, cat_df, pc_df