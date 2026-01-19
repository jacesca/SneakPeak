from pyspark.sql import SparkSession
from pyspark.sql.functions import desc

# Create SparkSession
spark = SparkSession.builder.getOrCreate()

# Create a sample DataFrame
data = [("Alice", 30), ("Bob", 28), ("Charlie", 34), ("Diana", 29)]
columns = ["Name", "Age"]
df = spark.createDataFrame(data, columns)

print("Original DataFrame:")
df.show()

# Sort DataFrame by 'Age' in descending order
sorted_df = df.sort(desc("Age"))

print("Sorted DataFrame (descending Age):")
sorted_df.show()
