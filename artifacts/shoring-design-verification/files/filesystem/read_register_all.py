import pandas as pd
df = pd.read_excel('/filesystem/Birchwood/PackageA/00_Program/Thelbridge_Verification_Register_PkgA.xlsx', sheet_name='REGISTER')
print(df.columns)
print(df.head())
