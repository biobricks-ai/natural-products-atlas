import pandas as pd
import os

input_path = "download/NPAtlas_download.tsv"
output_path = "brick/data.parquet"

os.makedirs("brick", exist_ok=True)

print(f"Reading {input_path}...")
# It's a TSV
df = pd.read_csv(input_path, sep="\t")

print("Columns:", df.columns.tolist())

# Rename columns to be more standard/friendly
rename_map = {
    "compound_smiles": "smiles",
    "compound_inchi": "inchi",
    "compound_inchikey": "inchikey",
    "npaid": "npaid",
    "compound_name": "name"
}

df = df.rename(columns=rename_map)

# Ensure smiles is present
if "smiles" not in df.columns:
    print("Warning: 'smiles' column not found (mapped from compound_smiles)")

# Convert numeric columns if they are object type
numeric_cols = ["compound_molecular_weight", "compound_accurate_mass", "compound_m_plus_h", "compound_m_plus_na"]
for col in numeric_cols:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors='coerce')

print(f"Writing {len(df)} records to {output_path}...")
df.to_parquet(output_path, compression="snappy")
print("Build complete.")
