import pandas as pd
df = pd.read_excel('/filesystem/Birchwood/PackageA/00_Program/Thelbridge_Verification_Register_PkgA.xlsx', sheet_name='REGISTER', header=0)
# Item ID is in the first column, but the data starts after the header
# Actually let's look at the data again, row 0 is the header.
# Let's find "048"
for index, row in df.iterrows():
    if str(row[0]) == '048':
        print(row)
