import shutil
from pathlib import Path

# Define project folders
BASE_DIR = Path(__file__).resolve().parent
SOURCE_FOLDER = BASE_DIR / "source_images"
DESTINATION_FOLDER = BASE_DIR / "organized_images"

# Create folders if they do not exist
SOURCE_FOLDER.mkdir(exist_ok=True)
DESTINATION_FOLDER.mkdir(exist_ok=True)

print("JPG File Organizer Started!")

# Find JPG and JPEG files
files = [
    file for file in SOURCE_FOLDER.iterdir()
    if file.is_file() and file.suffix.lower() in [".jpg", ".jpeg"]
]

if not files:
    print("No JPG files found in source_images folder.")
else:
    moved_count = 0

    for file in files:
        destination = DESTINATION_FOLDER / file.name

        # Handle duplicate filenames
        counter = 1
        while destination.exists():
            destination = DESTINATION_FOLDER / f"{file.stem}_{counter}{file.suffix}"
            counter += 1

        shutil.move(str(file), str(destination))
        print(f"Moved: {file.name}")
        moved_count += 1

    print(f"\nSuccessfully moved {moved_count} image(s)!")

print("Task completed.")
