import pandas as pd
df = pd.read_excel('/filesystem/Birchwood/PackageA/00_Program/Thelbridge_Verification_Register_PkgA.xlsx')
print(df[df['Item'].str.contains('051', na=False)] if 'Item' in df.columns else df)
# If 'Item' column name is different, need to print columns first.
print(df.columns)
