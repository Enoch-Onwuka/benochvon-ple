import pandas as pd
df = pd.read_excel('/filesystem/Birchwood/PackageA/05_Field/Settlement_Monitoring_BlockC.xlsx', sheet_name='Readings')
# Try to print the dataframe, make sure we see the last rows
pd.set_option('display.max_columns', None)
print(df)
