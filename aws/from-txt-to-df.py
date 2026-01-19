import re
import pandas as pd
from datetime import datetime

# Sample file content
file_content = """
Dates included from 2023-10-12 to 2023-12-12
Id\tName\tAge
1\tGina\t22
2\tJhon\t23
"""

# Split the content into lines
lines = file_content.strip().split('\n')

# Extract the first line (dates) and use regex to capture both dates
date_line = lines[0]
date_pattern = r'(\d{4}-\d{2}-\d{2})'
dates = re.findall(date_pattern, date_line)

# Parse the dates into datetime objects
start_date = datetime.strptime(dates[0], '%Y-%m-%d')
end_date = datetime.strptime(dates[1], '%Y-%m-%d')

# Extract the rest of the content (starting from the second line)
data_lines = lines[1:]

# Load the data into a pandas DataFrame, with the first row as headers
df = pd.DataFrame([x.split('\t') for x in data_lines[1:]], columns=data_lines[0].split('\t'))

# Display the results
print("Start Date:", start_date)
print("End Date:", end_date)
print("\nDataFrame:")
print(df)
