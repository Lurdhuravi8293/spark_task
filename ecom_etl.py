from pyspark.sql import SparkSession

# 1. Create SparkSession
spark = SparkSession.builder \
    .appName("Read Country Region CSV") \
    .master("local[*]") \
    .getOrCreate()

# 2. Load country_region.csv
region_df = spark.read.option("header", True).option("inferSchema", True) \
    .csv("/home/ubuntu/country_region.csv")

# 3. Show data
region_df.show()

# 4. Print schema (optional)
region_df.printSchema()

# 5. Stop SparkSession
spark.stop()
