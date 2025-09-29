from pyspark.sql import SparkSession, Row
from pyspark.sql.types import StructType, StructField, StringType

from src.data import product_category_pairs

def test_product_category_pairs_normal_case(
    spark: SparkSession,
):
    """
    Вход:
        Нормальые данные, соответствие продуктов и категорий 1 к 1.
        - Набор товаров
        - Набор категорий
        - Набор связей
    Выход:
        - Один набор соответствий товаров и их категорий
    """
    data = [(1, "Product A"), (2, "Product B")]
    sample_products_df = spark.createDataFrame(data, ["id", "name"])
    
    data = [(101, "Category X"), (102, "Category Y")]
    sample_categories_df = spark.createDataFrame(data, ["id", "name"])
    
    data = [(1, 101), (2, 102)]
    sample_product_categories_df = spark.createDataFrame(data, ["product_id", "category_id"])    
    
    result = product_category_pairs(
        sample_products_df,
        sample_categories_df,
        sample_product_categories_df
    )
    
    expected_data = [
        Row(product_name="Product A", category_name="Category X"),
        Row(product_name="Product B", category_name="Category Y")
    ]
    expected_df = spark.createDataFrame(expected_data)
    
    assert result.collect() == expected_df.collect()

def test_products_without_categories(
    spark: SparkSession,
    products_schema: StructType,
    categories_schema: StructType,
    product_categories_schema: StructType
):
    """
    Вход:
        Только товары
        - Набор товаров
        - Пустой набор категорий
        - Пустой набор связей
    Выход:
        - Один набор товаров с пустыми категориями
    """
    products = spark.createDataFrame([(1, "Product A")], products_schema)
    categories = spark.createDataFrame([], categories_schema)
    product_categories = spark.createDataFrame([], product_categories_schema)
    
    result = product_category_pairs(products, categories, product_categories)
    
    expected_schema = StructType([
        StructField("product_name", StringType(), True),
        StructField("category_name", StringType(), True)
    ])
    expected = spark.createDataFrame([("Product A", None)], expected_schema)
    
    assert result.collect() == expected.collect()

def test_categories_without_products(
    spark: SparkSession,
    products_schema: StructType,
    categories_schema: StructType,
    product_categories_schema: StructType
):
    """
    Вход:
        Только категории
        - Пустой набор товаров
        - Набор категорий
        - Пустой набор связей
    Выход:
        - Пустой набор
    """
    products = spark.createDataFrame([], products_schema)
    categories = spark.createDataFrame([(1, "X")], categories_schema)
    product_categories = spark.createDataFrame([], product_categories_schema)
    
    result = product_category_pairs(products, categories, product_categories)
    
    expected_schema = StructType([
        StructField("product_name", StringType(), True),
        StructField("category_name", StringType(), True)
    ])
    expected = spark.createDataFrame([], expected_schema)
    
    assert result.collect() == expected.collect()

def test_only_relationships(
    spark: SparkSession,
    products_schema: StructType,
    categories_schema: StructType,
    product_categories_schema: StructType
):
    """
    Вход:
        Только категории
        - Пустой набор товаров
        - Пустой набор категорий
        - Набор связей
    Выход:
        - Пустой набор
    """
    products = spark.createDataFrame([], products_schema)
    categories = spark.createDataFrame([], categories_schema)
    product_categories = spark.createDataFrame([(1, 2), (4, 3)], product_categories_schema)
    
    result = product_category_pairs(products, categories, product_categories)
    
    expected_schema = StructType([
        StructField("product_name", StringType(), True),
        StructField("category_name", StringType(), True)
    ])
    expected = spark.createDataFrame([], expected_schema)
    
    assert result.collect() == expected.collect()

def test_empty_datasets(
    spark: SparkSession,
    products_schema: StructType,
    categories_schema: StructType,
    product_categories_schema: StructType
):
    """
    Вход:
        Пустые наборы данных
        - Пустой набор товаров
        - Пустой набор категорий
        - Пустой набор связей
    Выход:
        - Пустой набор
    """    

    products = spark.createDataFrame([], products_schema)
    categories = spark.createDataFrame([], categories_schema)
    product_categories = spark.createDataFrame([], product_categories_schema)
    
    result = product_category_pairs(products, categories, product_categories)
    
    expected_schema = StructType([
        StructField("product_name", StringType(), True),
        StructField("category_name", StringType(), True)
    ])
    expected = spark.createDataFrame([], expected_schema)
    
    assert result.collect() == expected.collect()

def test_product_category_pairs_difficult_case(
    spark: SparkSession,
    products_schema: StructType,
    categories_schema: StructType,
    product_categories_schema: StructType
):
    """
    Вход:
        Наборы данных с соответствием многие ко многим
        - Набор товаров
        - Набор категорий
        - Набор связей
    Выход:
        - Непустой набор соответствий товаров и их категорий
    """    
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
    
    products = spark.createDataFrame(products, products_schema)
    categories = spark.createDataFrame(categories, categories_schema)
    product_categories = spark.createDataFrame(product_categories, product_categories_schema)
    
    result = product_category_pairs(products, categories, product_categories)
    
    expected_schema = StructType([
        StructField("product_name", StringType(), True),
        StructField("category_name", StringType(), True)
    ])
    
    expected_data = [
        ("Apple", "Fruit"),
        ("Apple", "Tropical"),
        ("Banana", "Fruit"),
        ("Carrot", "Vegetable"),
        ("Durian", None),
        ("Eggplant", "Nightshade"),
        ("Fig", "Fruit"),
        ("Honeydew", None),
    ]
    
    expected = spark.createDataFrame(expected_data, expected_schema)
    
    assert result.collect() == expected.collect()
    
def test_duplicate_relationships(
    spark: SparkSession,
    products_schema: StructType,
    categories_schema: StructType,
    product_categories_schema: StructType
):
    """
    Вход:
        Одна и та же связь продукт-категория дублируется
    Выход:
        - Уникальные пары (без дубликатов)
    """
    products = [(1, "Phone")]
    categories = [(10, "Electronics")]
    product_categories = [(1, 10), (1, 10), (1, 10)] 
    
    products_df = spark.createDataFrame(products, products_schema)
    categories_df = spark.createDataFrame(categories, categories_schema)
    product_categories_df = spark.createDataFrame(product_categories, product_categories_schema)
    
    result = product_category_pairs(products_df, categories_df, product_categories_df)
    
    expected_data = [("Phone", "Electronics")]
    expected_schema = StructType([
        StructField("product_name", StringType(), True),
        StructField("category_name", StringType(), True)
    ])
    expected = spark.createDataFrame(expected_data, expected_schema)
    
    assert result.collect() == expected.collect()

def test_orphaned_relationships(
    spark: SparkSession,
    products_schema: StructType,
    categories_schema: StructType,
    product_categories_schema: StructType
):
    """
    Вход:
        Связи ссылаются на несуществующие продукты или категории
    Выход:
        - Только валидные связи
    """
    products = [(1, "Valid Product")]
    categories = [(10, "Valid Category")]

    product_categories = [(1, 10), (999, 10), (1, 999), (999, 999)]
    
    products_df = spark.createDataFrame(products, products_schema)
    categories_df = spark.createDataFrame(categories, categories_schema)
    product_categories_df = spark.createDataFrame(product_categories, product_categories_schema)
    
    result = product_category_pairs(products_df, categories_df, product_categories_df)
    
    expected_data = [("Valid Product", None), ("Valid Product", "Valid Category")]
    expected_schema = StructType([
        StructField("product_name", StringType(), True),
        StructField("category_name", StringType(), True)
    ])
    expected = spark.createDataFrame(expected_data, expected_schema)
    
    assert result.collect() == expected.collect()
    
def test_large_dataset_performance(
    spark: SparkSession,
    products_schema: StructType,
    categories_schema: StructType,
    product_categories_schema: StructType
):
    """
    Вход:
        Большое количество записей
    Выход:
        - Корректная обработка без ошибок
    """
    products = [(i, f"Product_{i}") for i in range(1000)]
    categories = [(i, f"Category_{i}") for i in range(100)]
    product_categories = [(i, i % 100) for i in range(1000)]
    
    products_df = spark.createDataFrame(products, products_schema)
    categories_df = spark.createDataFrame(categories, categories_schema)
    product_categories_df = spark.createDataFrame(product_categories, product_categories_schema)
    
    result = product_category_pairs(products_df, categories_df, product_categories_df)
    
    assert result.count() == 1000