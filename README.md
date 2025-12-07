# Dashboard Icons Resizer for Proxmox

A Python script that downloads PNG icons from the [homarr-labs/dashboard-icons](https://github.com/homarr-labs/dashboard-icons) repository and resizes them for use in Proxmox descriptions.

Proxmox description fields **do not fully support CSS for image resizing**, so this script resizes images to **10% of their original size** to make them display correctly in small description boxes.

---

## Features

- Automatically downloads all PNG files from the GitHub repo.
- Resizes images to 10% of their original size while preserving aspect ratio.
- Saves resized images in a local folder (`resized_icons`).
- Handles large numbers of icons efficiently.

---

## Dependencies

- Python 3.8+
- [Pillow](https://pypi.org/project/Pillow/) (for image processing)
- [requests](https://pypi.org/project/requests/) (for downloading files)

---

## Usage

1. Clone this repository:

    git clone <your-repo-url>
    cd <your-repo-folder>

2. Run the script:

    python logo_resizer.py

3. Resized images will be saved in the `resized_icons` folder.

> **Tip:** Each image is resized to 10% of its original size. You can adjust this by editing the `resize factor` in the script.

---

## Important Notes / License for Images

- The images are sourced from [homarr-labs/dashboard-icons](https://github.com/homarr-labs/dashboard-icons), which is licensed under **GPL-3.0**.
- This repository **does not redistribute the images**. Running the script downloads the images directly from the original repo.
- If you redistribute any of the images downloaded with this script, you **must comply with the GPL-3.0 license**.

---

## License for This Script

This script is licensed under the **MIT License**. You are free to use, modify, and distribute it, even in commercial projects.

---

## Folder Structure

    Dashboard-logo-resizer/
    ├── logo_resizer.py       # main script
    ├── README.md             # this file
    ├── resized_icons/        # generated output folder
    └── requirements.txt      # list of dependencies

---

## Optional Improvements

- Add a configuration option to set the resizing percentage or output folder.
- Generate ready-to-use HTML snippets for Proxmox
