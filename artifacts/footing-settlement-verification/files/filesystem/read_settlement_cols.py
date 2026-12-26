import pandas as pd
df = pd.read_excel('/filesystem/Birchwood/PackageA/05_Field/Settlement_Monitoring_BlockC.xlsx')
print(df.columns)
print(df['Unnamed: 1'])
