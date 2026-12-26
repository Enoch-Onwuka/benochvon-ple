import pandas as pd
df = pd.read_excel('/filesystem/Birchwood/PackageA/05_Field/Settlement_Monitoring_BlockC.xlsx')
# Print all content, try to find the actual numbers
pd.set_option('display.max_rows', None)
print(df)
