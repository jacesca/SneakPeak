# DATABRICKS - EX
## 1. Load and Transform Data
> You need to process a customer dataset to identify high-value customers. Specifically, you will:
> 1. Read data from a CSV file with inferSchema option as true. 
> 2. Filter customers with a purchase amount more than 100 USD. 
> 3. Further filter to include only customers aged 30 or above. 
> 4. Use display(df) to show the final DataFrame.
```
# Initialize Spark session
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, round
from pyspark.sql.types import (StructType, StructField, 
                               IntegerType, StringType, DoubleType)
spark = SparkSession.builder.appName('Spark Playground').getOrCreate()

# Option 1: infer schema 
df_orifinal = spark.read.format('csv').option('header', 'true').option("inferSchema", "true").load('/datasets/customers.csv')
df_result = df_orifinal.select(
                         col("customer_id").cast('int').alias('customer_id'), 
                         "name", 
                         round(col("purchase_amount"), 1).alias("purchase_amount")
                       ).filter(
                         (df_orifinal['purchase_amount'] > 100) 
                         & (df_orifinal['age'] >= 30)
                       )

# Option 2: definse simple schema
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

# Option 3: complex schema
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

## 2. Handling Null Values
> You are provided with a dataset containing customer information. The dataset may have missing values in the customer_id or email columns. Your task is to filter out any rows where either customer_id or email is null.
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

## 3. Total Purchases by Customer
> Given a dataset of customer purchases, your task is to group the data by customer and calculate the total purchase amount for each customer. You will need to group by customer_id and sum up the purchase_amount for each individual.
>
> Order the result by customer_id
> 
> Use display(df) to show the final DataFrame.
```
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

# option 1: spark approach
df_result = df_original.groupBy("customer_id")\
                       .agg(F.sum('purchase_amount').alias('total_purchase'))\
                       .sort('customer_id')

# option 2: sql approach
df_original.createOrReplaceTempView("customer_purchases")
df_result = spark.sql("""
select customer_id, sum(purchase_amount) as total_purchase
from customer_purchases
group by customer_id
order by customer_id
""")
```

## 4. Running Payroll
> You work in the payroll department and are asked to process the payroll data of a company. You are given two DataFrames: `employees` and `payroll`. `employees` contains employee information, and `payroll` contains the payroll data.
> 
> Write a function that returns the calculated pay for each employee.
```

from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.sql import Window as W

spark = SparkSession.builder.appName('Spark Playground').getOrCreate()

# Assume the dataframes employees, payroll are already initialized.
# Option 1: Spark approach
df_result = employees.select(
                       'employee_id', 
                       'name', 
                       'position'
                     ).join(
                       payroll, 
                       on="employee_id",
                       how="inner"
                     ).select(
                       employees['employee_id'],
                       employees['name'],
                       payroll['hours_worked'],
                       payroll['hourly_rate'],
                       employees['position']
                     ).withColumn(
                       'pay',
                       F.when(
                         F.col('hours_worked') > 40,
                         ((F.col("hours_worked") - 40) * F.col("hourly_rate") * 1.5) + (40 * F.col("hourly_rate"))
                       ).otherwise(
                         F.col('hours_worked') * F.col('hourly_rate')
                       )
                     ).select(
                       'employee_id',
                       'name',
                       'pay',
                       'position'
                     ).sort(
                       'employee_id'
                     )

# Option 2: Sql approach
employees.createOrReplaceTempView('employees')
payroll.createOrReplaceTempView('payroll')
df_result = spark.sql("""
select e.employee_id, e.name,
       case when p.hours_worked > 40
       then ((p.hours_worked - 40) * p.hourly_rate * 1.5) + (40 * p.hourly_rate)
       else p.hours_worked * p.hourly_rate
       end as pay,
       e.position
from employees as e
inner join payroll as p on e.employee_id = p.employee_id
order by e.employee_id
""")

# Write the logic and display the final dataframe
display(df_result)
```

## 5. Food and Beverage Sales
> You are in the Food and Beverage Industry and are given 3 DataFrames containing information about various products. Your task is to processes and combines the data from these DataFrames.
```

from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.sql import Window as W

spark = SparkSession.builder.appName('Spark Playground').getOrCreate()

# Assume the dataframes products, sales, inventory are already initialized.
df_result = sales.join(
                   F.broadcast(products),
                   products['product_id'] == sales['product_id'],
                   "right"
                 ).groupBy(
                   products['product_id'],
                   products['name'],
                   products['category']
                 ).agg(
                   F.sum(F.coalesce('quantity', F.lit(0))).alias('total_quantity'),
                   F.sum(F.coalesce('revenue', F.lit(0))).alias('total_revenue')
                 ).join(
                   inventory,
                   products['product_id'] == inventory['product_id'],
                   'left'
                 ).groupBy(
                   products['product_id'],
                   products['name'],
                   products['category'],
                   'total_quantity',
                   'total_revenue'
                 ).agg(
                   F.sum(F.coalesce('stock', F.lit(0))).alias('total_stock')
                 ).select(
                   'category',
                   'name',
                   'product_id',
                   'total_quantity',
                   'total_revenue',
                   'total_stock'
                 ).sort(
                   'category',
                   'name',
                   'product_id'
                 )

# Write the logic and display the final dataframe
display(df_result)
```

## 6. Word Count Program in PySpark
> Write a PySpark program to count the occurrences of each word in a given text file. The solution must utilize RDD transformations and actions for processing, and then convert the final RDD into a DataFrame for output. Sort DataFrame by count in descending order.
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