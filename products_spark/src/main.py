from .connection import create_spark_session
from .data import generate_sample_data, product_category_pairs

def main():
    spark = create_spark_session()
    prod_df, cat_df, pc_df = generate_sample_data(spark)
    result = product_category_pairs(
        products_df=prod_df,
        categories_df=cat_df,
        product_categories_df=pc_df
    )
    result.show()

if __name__ == "__main__":
    main()