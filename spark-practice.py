import findspark
findspark.init()
from pyspark.sql import SparkSession
from pyspark.sql.functions import col



# Initialize Spark session
print("Creating Spark session...")
spark = SparkSession.builder.master("local[*]").appName("testing").getOrCreate()


df = spark.read.option("header", True).csv("Testing.csv")

# spark.read \
#     .option("header", True) \
#    .option("inferSchema", "true") \
#     .csv("Testing.csv")


df.show(1)
print("Counted rows = " , df.count())
print("Count of cloumns: " , len(df.columns))
print("These are the columns:")
print(df.columns)

df.select("City").distinct().show()

df.filter((col("UnitCost").cast("double") > 30) & (col("Channel") == "Online")).show()
# df.select("UnitCost", "Channel").show()

df = df.dropna(subset=["OrderID", "Price"])

df.show()

df.drop("City").show()

df = df.withColumn("Profitx2", col("Profit") * 2.0)

df.show()

# If you want to use SQL queries, this creates a temporary view of the dataframe as a sql table called tableDF
sqlDF = df.createOrReplaceTempView("tableDF")

# Same thing
spark.sql("select * from tableDF where UnitCost < 50.0 ").show()
df.filter(col("UnitCost") < 50.0).show()





#df.printSchema()

 
#  RDD Example
#y=2
#data = [1, 2, 2, 3, 0, 4, 4, 5]
#rdd = spark.sparkContext.parallelize(data)
#rdd2 = rdd.map(lambda x: (x % y,x))

#print("Sum of all values: " ,rdd.reduce(lambda x, y: x + y))
#print(rdd2.collect())
#print("ReduceByKey call: " ,rdd2.reduceByKey(lambda x, y: x + y).collect())
#print("GroupByKey call: " ,rdd2.groupByKey().mapValues(list).collect())
#print("Distinct call: " ,rdd2.distinct().collect())
#print("Distinct and sort call: " ,rdd2.distinct().sortByKey().collect())

#Testing Commit

# SQL Example
#data = {("Alice", 34), ("Bob", 45), ("Cathy", 29)}
#columns = ["Name", "Age"]
#sqldf = spark.createDataFrame(data, columns).createOrReplaceTempView("sqldf")
#spark.sql("SELECT * FROM sqldf ORDER BY Age ASC").show()
#spark.sql()


#sparkDF = spark.read.csv("Dataset50.csv", header=True, inferSchema=True)

#sparkDF.select("OrderID", "OrderQty").show(5)
#sparkDF.sort("OrderID").explain(True)
#col1 = "OrderID"
#col2 = "Profit"

#sqlDF = sparkDF.createOrReplaceTempView("tableDF")
#spark.sql(f"SELECT `{col1}`, `{col2}` FROM tableDF WHERE profit < 2000 LIMIT 10 ").show()
#spark.sql("SELECT `Order ID`, `OrderQty` FROM sqlDF LIMIT 10").show()




spark.stop()





