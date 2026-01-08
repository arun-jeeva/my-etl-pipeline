from pyspark.sql import SparkSession

# Initialize Spark with Iceberg/Ozone configs
spark = SparkSession.builder \
    .appName("VSCode-to-Hadoop-Test") \
    .config("spark.sql.catalog.ozone", "org.apache.iceberg.spark.SparkCatalog") \
    .config("spark.sql.catalog.ozone.type", "hadoop") \
    .config("spark.sql.catalog.ozone.warehouse", "ofs://localhost:9862/jeeva/iceberg-data") \
    .getOrCreate()

# Create dummy data
data = [("Ozone", 1), ("Iceberg", 2), ("Spark", 3)]
df = spark.createDataFrame(data, ["component", "id"])

# Show and Write
df.show()
print("Writing to Ozone...")
# df.write.toTable("ozone.db.test_table") 

spark.stop()