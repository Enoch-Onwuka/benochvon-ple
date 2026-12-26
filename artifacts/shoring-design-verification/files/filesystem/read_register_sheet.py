import pandas as pd
df = pd.read_excel('/filesystem/Birchwood/PackageA/00_Program/Thelbridge_Verification_Register_PkgA.xlsx', sheet_name='REGISTER')
# Find Item 048
item_048 = df[df['Item ID'] == 48]
print(item_048.to_string())
