import xml.etree.ElementTree as ET
import xmltodict
import pandas as pd

tree = ET.parse('data.xml')
root = tree.getroot()
data = ET.tostring(root)

mydict = xmltodict.parse(data)
df = pd.json_normalize(mydict, sep='_')
print(df.head())