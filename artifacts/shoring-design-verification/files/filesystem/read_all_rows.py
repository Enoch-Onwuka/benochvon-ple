import pandas as pd
df = pd.read_excel('/filesystem/Birchwood/PackageA/00_Program/Thelbridge_Verification_Register_PkgA.xlsx', sheet_name='REGISTER', header=None)
# Print from row 37 to the end
print(df.iloc[37:].to_string())
