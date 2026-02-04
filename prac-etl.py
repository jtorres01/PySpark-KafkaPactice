from pyspark.sql import SparkSession
from pyspark.sql.functions import col



# Initialize Spark session
print("Creating Spark session...")
spark = SparkSession.builder.appName("prac-elt").getOrCreate()

df = spark.read.option("header", True).csv("Testing.csv")


df.createOrReplaceTempView("tableDF")


sqldf = spark.sql("select * from tableDF")

# df.filter(col("UnitCost") < 50.0).show()
# sqldf.filter(col("UnitCost") < 50.0).show()

df3 = spark.sql("Select City || ' ' || Profit as Merged_cityProfit from tableDF")
print("------------------------------------")
print("showing spark sql dataframe")
spark.sql("Select * from tableDF").show()

df3.show()

df = df.withColumn("ProfitTest" , col("Profit") * 2.0)
df = df.drop("Profit")

df.show(1)
