from pyspark.sql import SparkSession
from pyspark.ml.feature import OneHotEncoder, StringIndexer


spark = SparkSession.builder.getOrCreate()

fd = spark.createDataFrame(
    [(1.0, "a"), (1.5, "a"), (10.0, "b"), (3.2, "c")],
    ["x", "c"]
)

ss = StringIndexer(inputCol="c", outputCol="c_idx")
ff = ss.fit(fd).transform(fd)
print('1. From str to number')
ff.show()

oe = OneHotEncoder(inputCol="c_idx", outputCol="c_idx_vec")
oe.setDropLast(False)
oe = oe.fit(ff)
fl = oe.transform(ff)
print('2. Vectorized')

# Get c and its repective index. One hot encoder will put those
# on same index in vector
colIdx = fl.select("c", "c_idx").distinct().rdd.collectAsMap()
print('Index: ', colIdx)

colIdx = sorted((value, "ls_" + key) for (key, value) in colIdx.items())
print(colIdx)

print('3. Transformed')
newCols = list(map(lambda x: x[1], colIdx))
actualCol = fl.columns
allColNames = actualCol + newCols
print(f'''
New: {newCols}
Actual: {actualCol}
All: {allColNames}
''')


def extract(row):
    return tuple(map(lambda x: row[x], row.__fields__)) + \
        tuple(row.c_idx_vec.toArray().tolist())


result = fl.rdd.map(extract).toDF(allColNames)
for col in newCols:
    result = result.withColumn(col, result[col].cast("int"))
result.show(20, False)
result[result.columns[:-1]].show(20, False)
