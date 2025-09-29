# Pyspark

## Содержимое 

#### connection.py
Содержит функцию create_spark_session, отвечающию за создание объекта SparkSession для доступа к Apache Spark.

#### data.py
Содержит product_category_pairs, которую нужно было реализовать для выполнения задания, а также тестовые даннные.

#### main.py
Точка входа приложения.

## Запуск
Выполните команду

```python
python -m src.main
```

## Тесты

Тесты были выполнены с помощью библиотеки pytest.

#### Запуск

Для запуска тестов для функции product_category_pairs выполните команду из корня проекта:

```python
python -m pytest tests/test_product_category_pairs.py -v
```