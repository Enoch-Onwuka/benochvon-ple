import pandas as pd
df = pd.read_excel('/filesystem/Birchwood/PackageA/00_Program/Thelbridge_Verification_Register_PkgA.xlsx', sheet_name='REGISTER')
# Look at row 51 (which is probably index 51 in the dataframe if it's the 52nd row)
print(df.iloc[51])
