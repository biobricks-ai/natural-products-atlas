import requests
import os

url = "https://www.npatlas.org/static/downloads/NPAtlas_download.tsv"
output_path = "download/NPAtlas_download.tsv"

os.makedirs("download", exist_ok=True)

print(f"Downloading {url} to {output_path}...")
response = requests.get(url, stream=True)
response.raise_for_status()

with open(output_path, "wb") as f:
    for chunk in response.iter_content(chunk_size=8192):
        f.write(chunk)

print("Download complete.")
