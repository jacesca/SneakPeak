import pandas as pd
import great_expectations as gx
# Other rules: https://greatexpectations.io/expectations/


# reading the file
df = pd.read_csv('inventory_sample.csv')
# print(df.head())

# Get the ephemeral data context
context = gx.get_context()
assert type(context).__name__ == "EphemeralDataContext"

# Add a pandas data source
data_source = context.data_sources.add_pandas(name="inventory_parts")

# Add a Data Asset to the Data Source
data_asset = data_source.add_dataframe_asset(name="inventory_parts_asset")

# Define the Batch Definition name
batch_definition_name = "inventory_parts_batch"

# Add the Batch Definition
batch_definition = data_asset.add_batch_definition_whole_dataframe(batch_definition_name)   # noqa
assert batch_definition.name == batch_definition_name

# Define the Batch Parameters
batch_parameters = {"dataframe": df}

# Retrieve the Batch
batch = batch_definition.get_batch(batch_parameters=batch_parameters)

# Create an Expectation Suite
expectation_suite_name = "inventory_parts_suite"
suite = gx.ExpectationSuite(name=expectation_suite_name)

# Add Expectations
suite.add_expectation(gx.expectations.ExpectColumnValuesToNotBeNull(column="inventory_id"))   # noqa
suite.add_expectation(gx.expectations.ExpectColumnValuesToBeUnique(column="part_num"))   # noqa
suite.add_expectation(gx.expectations.ExpectColumnMeanToBeBetween(column="quantity", min_value=0, max_value=10))   # noqa
suite.add_expectation(gx.expectations.ExpectColumnToExist(column="quantity"))
suite.add_expectation(gx.expectations.ExpectColumnValueLengthsToBeBetween(column="part_num", min_value=5, max_value=12))   # noqa
suite.add_expectation(gx.expectations.ExpectColumnValuesToMatchRegex(column="part_num", regex=r"^\w{5,12}$"))   # noqa
suite.add_expectation(gx.expectations.ExpectTableRowCountToEqual(value=100))   # noqa
suite.add_expectation(gx.expectations.ExpectTableRowCountToBeBetween(min_value=100))   # noqa

# Add the Expectation Suite to the Context
context.suites.add(suite)

# Validate the Data Against the Suite
validation_results = batch.validate(suite)

# Evaluate the Results
print(validation_results)
