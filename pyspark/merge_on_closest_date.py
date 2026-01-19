from datetime import date
from pyspark.sql import SparkSession, Row, functions as F
from pyspark.sql.window import Window


spark = SparkSession.builder.getOrCreate()

# eval DataFrame in notebooks
spark.conf.set('spark.sql.repl.eagerEval.enabled', True)

# activate gpu
spark.conf.set("spark.driver.resource.gpu.amount", "1")

# To ilustrate the merge_asof in PySpark
df_A = spark.createDataFrame([
    Row(Column1='A', Datetime=date(2019, 2, 3)),
    Row(Column1='B', Datetime=date(2019, 3, 2)),
])

df_B = spark.createDataFrame([
    Row(Key='A', Datetime=date(2019, 1, 1)),
    Row(Key='B', Datetime=date(2019, 1, 15)),
    Row(Key='A', Datetime=date(2019, 2, 1)),
    Row(Key='B', Datetime=date(2019, 2, 15)),
    Row(Key='A', Datetime=date(2019, 3, 1)),
    Row(Key='B', Datetime=date(2019, 3, 15)),
])

df_A = df_A.withColumn('Key', F.lit(None))
df_B = df_B.withColumn('Column1', F.lit(None))

df3 = df_A.unionByName(df_B)

w = Window().orderBy('Datetime', 'Column1').rowsBetween(Window.unboundedPreceding, -1)    # noqa
df3.withColumn('Key', F.last('Key', True).over(w)).filter(~F.isnull('Column1')).show()  # noqa
