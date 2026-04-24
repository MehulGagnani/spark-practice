from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("Test").getOrCreate()

print("Job started")

df = spark.range(10)
df.show()

print("Feature added")