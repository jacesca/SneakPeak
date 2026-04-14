# Databricks

## Create table
```
spark.sql("CREATE TABLE my_delta_table (id INT, name STRING, age INT) USING DELTA")
```

## UPSERT Query
```
MERGE INTO target_table AS t
USING source_table AS s ON t.id = s.id
WHEN MATCHED THEN UPDATE SET *
WHEN NOT MATCHED THEN INSERT *
```

## DELTA VERSION
SQL >> 
```
SELECT * FROM my_delta_table VERSION AS OF 5
```

PYSPARK >> 
```
spark.read.format("delta").option("versionAsOf", 5).table("my_delta_table")
```

## READ AVROFILE
```
df = spark.read.format("avro").load("path/to/avro/file")
```

## DATA FORMAT
> - CSV: Simple and widely used, but lacks schema information and doesn't support complex types.
> - JSON: Human-readable and supports nested structures; slower and more verbose than binary formats.
> - Parquet: Columnar, compressed, and efficient for queries on specific columns. Ideal for big data processing.
> - ORC: Similar to Parquet, optimized for the Hadoop ecosystem; best for Hive workloads.
> - Avro: Row-based, schema-evolution-friendly, and good for streaming or serialization.
> - Delta: Built on Parquet with support for ACID transactions, versioning, and efficient updates.

## NARROW VS WIDE TRANSFORMATION
### Narrow Transformations
> Data required to compute the records in a single partition resides in the same partition of the parent RDD.
>
> There is no data shuffling across the cluster.
> 
> These are fast and efficient.
>
> Examples: map(), filter(), union(), sample()

### Wide Transformations
> Data from multiple partitions may be required to compute a single partition in the child RDD.
>
> This involves a shuffle i.e. data is moved across the network.
> 
> These are slower and more expensive.
>
> Examples: groupByKey(), reduceByKey(), join(), distinct()

## MERGE SCHEMA IN AVROFILE
```
df = spark.read.format("avro").option("mergeSchema", "true").load("path/to/avro/files")
```
## MINIMIZE SHUFFLES >> REPARTITION()
```
repartitioned_df = result_df.repartition(4, "country")
```
## COALESCE
```
coalesced_df = result_df.coalesce(10)

result_df.write \
    .mode("overwrite") \
    .partitionBy("country") \
    .parquet("/data/sales/")
```

## COMPLETE EXAMPLE
```
final_df = (
    spark.sql("""
        SELECT country, SUM(amount) AS total_amount
        FROM sales
        GROUP BY country
    """)
    .repartition("country")  # good for grouping
    .coalesce(1)              # final single output file
)

final_df.write.mode("overwrite").parquet("/output/sales_summary")
```

## Starting
```
# Initialize Spark session
from pyspark.sql import SparkSession
spark = SparkSession.builder.appName('Spark Playground').getOrCreate()

# Load the customers.csv dataset
df = spark.read.format('csv').option('header', 'true').load('/samples/customers.csv')

# Show the first few rows of the DataFrame
df.show(5)

# Display the DataFrame using the display() function.
display(df)
```

## CONVERTING PARQUET TO DELTA
```
# Read the Parquet file
df = spark.read.format("parquet").load("path/to/parquet/file")

# Write as Delta format
df.write.format("delta").save("path/to/delta/output")
```

## EXAMPLES
### READ AND WRITE CSV
```
# Reading a CSV file
df = spark.read.csv("path/to/file.csv", header=True, inferSchema=True)

# Writing to a CSV file
df.write.csv("output/path", header=True)
```

### NULL VALUES
```
df.na.drop()            # Drops rows with any null values
df_clean = df.na.drop(subset=["name"])
df.na.drop(thresh=2).   # keeps only row with at least 2 
                        # non null values
df.na.fill(0)           # Replaces nulls with 0
df.na.replace("NA", None)  # Replaces 'NA' string with None
df_clean = df.na.replace("NA", None, subset=["name"])
```

### LOAD AND TRANSFORM
```
# Initialize Spark session
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, round
spark = SparkSession.builder.appName('Spark Playground').getOrCreate()

#Copy the starter code or load the file path available in the problem statement 
df_orifinal = spark.read.format('csv').option('header', 'true').option("inferSchema", "true").load('/datasets/customers.csv')
df_result = df_orifinal.select(
                         col("customer_id").cast('int').alias('customer_id'), 
                         "name", 
                         round(col("purchase_amount"), 1).alias("purchase_amount")
                       ).filter(
                         (df_orifinal['purchase_amount'] > 100) 
                         & (df_orifinal['age'] >= 30)
                       )

# Display the final DataFrame using the display() function.
display(df_result)
```

### LOAD WITH SCHEMA (SIMPLE)
```
# Initialize Spark session
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, round
spark = SparkSession.builder.appName('Spark Playground').getOrCreate()

#Copy the starter code or load the file path available in the problem statement 
schema = """
customer_id INT,
name STRING,
email STRING,
age INT,
purchase_amount DOUBLE
"""

df_orifinal = spark.read.format('csv').schema(schema).option('header', 'true').load('/datasets/customers.csv')
df_result = df_orifinal.select(
                         "customer_id", 
                         "name", 
                         round(col("purchase_amount"), 1).alias("purchase_amount")
                       ).filter(
                         (df_orifinal['purchase_amount'] > 100) 
                         & (df_orifinal['age'] >= 30)
                       )

# Display the final DataFrame using the display() function.
display(df_result)
```

### LOAD WITH SCHEMA (COMPLEX)
```
# Initialize Spark session
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, round
from pyspark.sql.types import (StructType, StructField, 
                               IntegerType, StringType, DoubleType)
spark = SparkSession.builder.appName('Spark Playground').getOrCreate()

#Copy the starter code or load the file path available in the problem statement 
schema = StructType([
  StructField("customer_id", IntegerType(), True),
  StructField("name", StringType(), True),
  StructField("email", StringType(), True),
  StructField("age", IntegerType(), True),
  StructField("purchase_amount", DoubleType(), True)
])

df_orifinal = spark.read.format('csv').schema(schema).option('header', 'true').load('/datasets/customers.csv')
df_result = df_orifinal.select(
                         "customer_id", 
                         "name", 
                         round(col("purchase_amount"), 1).alias("purchase_amount")
                       ).filter(
                         (df_orifinal['purchase_amount'] > 100) 
                         & (df_orifinal['age'] >= 30)
                       )

# Display the final DataFrame using the display() function.
display(df_result)
```

### HANDLING NULL VALUES
```
# Initialize Spark session
from pyspark.sql import SparkSession
from pyspark.sql.functions import col
spark = SparkSession.builder.appName('Spark Playground').getOrCreate()

#Copy the starter code or load the file path available in the problem statement 
schema = """
customer_id DOUBLE,
name STRING,
email STRING,
age INT
"""

df_original = spark.read.format('csv')\
                   .schema(schema)\
                   .option('header', True)\
                   .option("nullValue", "None")\
                   .load('/datasets/customers_raw.csv')
df_result = df_original.filter(col("customer_id").isNotNull() & col("email").isNotNull())

# Display the final DataFrame using the display() function.
display(df_result)
```

### SQL AND GROUP BY
```
# Initialize Spark session
from pyspark.sql import SparkSession
from pyspark.sql.functions import sum
spark = SparkSession.builder.appName('Spark Playground').getOrCreate()

#Copy the starter code or load the file path available in the problem statement 
schema = """
customer_id INT,
name STRING,
product_id INT,
purchase_date DATE,
purchase_amount INT
"""

df_original = spark.read.format('csv')\
                   .schema(schema)\
                   .option('header', True)\
                   .load('/datasets/customer_purchases.csv')

# Option 1
df_result = df_original.groupBy("customer_id")\
                       .agg(sum("purchase_amount").alias("total_purchase"))\
                       .sort("customer_id")

# Option 2
df_original.createOrReplaceTempView("customer_purchases")

df_result = spark.sql("""
select customer_id, sum(purchase_amount) as total_purchase
from customer_purchases
group by customer_id
order by customer_id
""")

# Display the final DataFrame using the display() function.
display(df_result)
```

### SQL AND JOIN
```
from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.sql import Window as W
spark = SparkSession.builder.appName('Spark Playground').getOrCreate()

# Assume the dataframes employees, payroll are already initialized.

# Write the logic and display the final dataframe
# Option 1
df_result = employees.select("employee_id", "name", "position")\
                     .join(payroll,
                           on="employee_id",
                           how="inner"
                     ).select(
                       employees["employee_id"],
                       employees["name"],
                       payroll["hours_worked"],
                       payroll["hourly_rate"],
                       employees["position"]
                     ).withColumn(
                       "pay",
                       F.when(
                         F.col("hours_worked") > 40,
                         ((F.col("hours_worked") - 40) * F.col("hourly_rate") * 1.5) + (40 * F.col("hourly_rate"))
                       ).otherwise(F.col("hours_worked") * F.col("hourly_rate"))
                     ).select(
                       "employee_id",
                       "name",
                       "pay",
                       "position"
                     ).sort("employee_id")

# Option 2
employees.createOrReplaceTempView("employees")
payroll.createOrReplaceTempView("payroll")

df_result = spark.sql("""
select e.employee_id, e.name,
       case when p.hours_worked > 40 then ((p.hours_worked - 40) * p.hourly_rate * 1.5) + (40 * p.hourly_rate)
            else p.hours_worked * p.hourly_rate end as pay,
       e.position
from employees as e
inner join payroll as p on e.employee_id = p.employee_id
order by e.employee_id
""")
display(df_result)
```

### SQL AND BROADCAST AND NULL AGG HANDLING
```
from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.sql import Window as W
spark = SparkSession.builder.appName('Spark Playground').getOrCreate()

# Assume the dataframes products, sales, inventory are already initialized.

# Write the logic and display the final dataframe
df_result = sales.join(
              F.broadcast(products),
              products["product_id"] == sales["product_id"],
              "right"
            ).groupBy(
              products["product_id"],
              products["name"],
              products["category"]
            ).agg(
              F.sum(F.coalesce("quantity", F.lit(0))).alias("total_quantity"),
              F.sum(F.coalesce("revenue", F.lit(0))).alias("total_revenue")
            ).join(
              inventory,
              products["product_id"] == inventory["product_id"],
              "left"
            ).groupBy(
              products["product_id"],
              products["name"],
              products["category"],
              "total_quantity",
              "total_revenue"
            ).agg(
              F.sum(F.coalesce("stock", F.lit(0))).alias("total_stock")
            ).select(
              "category",
              "name",
              "product_id",
              "total_quantity",
              "total_revenue",
              "total_stock"
            ).sort("category", "name", "product_id")
display(df_result)
```

### RDD TABLES
```
# Initialize Spark session
from pyspark.sql import SparkSession
from pyspark.sql.functions import col
spark = SparkSession.builder.appName('Spark Playground').getOrCreate()

#Copy the starter code or load the file path available in the problem statement 
text_rdd = spark.sparkContext.textFile('/datasets/notes.txt')
word_rdd = text_rdd.flatMap(
              lambda line: line.split()
            ).map(
              lambda word: (word, 1)
            ).reduceByKey(
              lambda a, b: a + b
            )
word_df = spark.createDataFrame(word_rdd, schema=["word", "count"])
df_result = word_df.sort(col("count").desc())
# display(word_rdd.toDF())

# Display the final DataFrame using the display() function.
display(df_result)
```

### COLLECT, SHOW, COUNT
```
from pyspark.sql import SparkSession
spark = SparkSession.builder.appName("Example").getOrCreate()

# COLLECT
df = spark.createDataFrame([(14, "Tom"), (23, "Alice"), (16, "Bob")], ["age", "name"])
df.collect()

# SHOW (default n=20)
data = [("Alice", 25), ("Bob", 30)]
columns = ["Name", "Age"]
df = spark.createDataFrame(data, columns)
df.show()

# COUNT (number of rows in df)
df = spark.createDataFrame(
    [(14, "Tom"), (23, "Alice"), (16, "Bob")], ["age", "name"])
df.count()
```

### CACHE, PERSIST
> The difference between cache and persist operations is purely syntactic. cache is a synonym of persist or persist(MEMORY_ONLY), i.e. cache is merely persist with the default storage level MEMORY_ONLY
> 
> Persist() We can save the intermediate results in 5 storage levels.
>
> - MEMORY_ONLY
> - MEMORY_AND_DISK
> - MEMORY_ONLY_SER
> - MEMORY_AND_DISK_SER
> - DISK_ONLY
```
from pyspark.sql import SparkSession
spark = SparkSession.builder.appName("Example").getOrCreate()

# CACHE
df = spark.range(1)
df.cache()
df.explain()

# PERSIST
df = spark.range(1)
df.persist()
df.explain()
```

### REPARTITION, COALESCE
```
from pyspark.sql import functions as sf
df = spark.range(0, 64, 1, 9).withColumn(
    "name", sf.concat(sf.lit("name_"), sf.col("id").cast("string"))
).withColumn(
    "age", sf.col("id") - 32
)
df.select(
    sf.spark_partition_id().alias("partition")
).distinct().sort("partition").show()

# REPARTITION
df.repartition(10).select(
    sf.spark_partition_id().alias("partition")
).distinct().sort("partition").show()
df.repartition(7, "age").select(
    sf.spark_partition_id().alias("partition")
).distinct().sort("partition").show()

# COALESCE
df.coalesce(5).select(
    sf.spark_partition_id().alias("partition")
).distinct().sort("partition").show()
```

### MATERIALIZED VIEW
```
from pyspark import pipelines as dp

@dp.materialized_view
def regional_sales():
  partners_df = spark.read.table("partners")
  sales_df = spark.read.table("sales")
  return (
    partners_df.join(sales_df, on="partner_id", how="inner")
  )
```

### SORT
```
from pyspark.sql.functions import desc

## 1. Using pyspark.sql.functions.desc()
# Sort by a single column in descending order
sorted_df = df.sort(desc("column_name"))
# or
sorted_df = df.orderBy(desc("column_name"))

## 2. Using the .desc() method on a Column object
# Sort by a single column in descending order
sorted_df = df.sort(df.column_name.desc())
# or
sorted_df = df.orderBy(df.column_name.desc())

## 3. Using the ascending=False parameter
# Sort by a single column in descending order
sorted_df = df.sort("column_name", ascending=False)
# or
sorted_df = df.orderBy("column_name", ascending=False)

# Sort by multiple columns all in descending order
sorted_df = df.orderBy(["col1", "col2"], ascending=False)
```

**PARQUET (COL BASE) - AVRO (ROW BASE, OPTIMIZED FOR STREAMING) - DELTA (COL BASE, ACID)**


*** Z-ORDER ***
```
OPTIMIZE orders 
WHERE year = 2023 AND month = 9
ZORDER BY (day)
```
