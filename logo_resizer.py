import os
import requests
from PIL import Image
from io import BytesIO

# GitHub repo info
owner = "homarr-labs"
repo = "dashboard-icons"
branch = "main"

# Output folder
output_folder = "resized_icons"
os.makedirs(output_folder, exist_ok=True)

# 1. Get all files in the repo using the Git Trees API recursively
trees_url = f"https://api.github.com/repos/{owner}/{repo}/git/trees/{branch}?recursive=1"
response = requests.get(trees_url)
response.raise_for_status()
tree_data = response.json().get("tree", [])

# Filter for PNG files
png_files = [f for f in tree_data if f["path"].lower().endswith(".png")]

print(f"Found {len(png_files)} PNG files in the repo.")

# 2. Download and resize PNGs
for file_info in png_files:
    file_name = os.path.basename(file_info["path"])
    output_path = os.path.join(output_folder, file_name)

    # Skip files that already exist
    if os.path.exists(output_path):
        print(f"Skipping {file_name} (already exists)")
        continue

    # Download raw file
    raw_url = f"https://raw.githubusercontent.com/{owner}/{repo}/{branch}/{file_info['path']}"
    r = requests.get(raw_url)
    if r.status_code == 200:
        img = Image.open(BytesIO(r.content))
        # Resize to 10% of original
        new_width = max(1, int(img.width * 0.1))
        new_height = max(1, int(img.height * 0.1))
        img_resized = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
        img_resized.save(output_path)
        print(f"Saved {file_name}")
    else:
        print(f"Failed to download {file_name}")

print("All done! Resized images are in:", output_folder)
