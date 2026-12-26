import pandas as pd
xls = pd.ExcelFile('/filesystem/Birchwood/PackageA/05_Field/Settlement_Monitoring_BlockC.xlsx')
for sheet_name in xls.sheet_names:
    print(f"Sheet: {sheet_name}")
    df = pd.read_excel(xls, sheet_name=sheet_name)
    print(df.head())
