import pandas as pd
xls = pd.ExcelFile('/filesystem/Birchwood/PackageA/00_Program/Thelbridge_Verification_Register_PkgA.xlsx')
for sheet_name in xls.sheet_names:
    print(f"Sheet: {sheet_name}")
    df = pd.read_excel(xls, sheet_name=sheet_name)
    # Check if there's any column that might contain '051'
    for col in df.columns:
        if df[col].astype(str).str.contains('051', na=False).any():
            print(f"Found '051' in column: {col} of sheet: {sheet_name}")
            print(df[df[col].astype(str).str.contains('051', na=False)])
