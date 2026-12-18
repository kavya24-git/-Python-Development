import os
import shutil
import pathlib
import hashlib
import logging
import argparse

# Logging setup
logging.basicConfig(
    filename="file_organiser.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# File extension mappings to category folders
CATEGORY_MAPPING = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".csv", ".pptx"],
    "Archives": [".zip", ".tar", ".gz", ".rar"],
    "Audio_Video": [".mp3", ".mp4", ".mkv", ".wav"],
    "Code": [".py", ".html", ".css", ".js", ".json"]
}

def get_file_hash(filepath):
    """Calculates SHA256 hash to find duplicate files."""
    hasher = hashlib.sha256()
    with open(filepath, "rb") as f:
        while chunk := f.read(8192):
            hasher.update(chunk)
    return hasher.hexdigest()

def organize_folder(target_dir, dry_run=False):
    target_path = pathlib.Path(target_dir)
    
    if not target_path.exists():
        print(f"Error: Target directory '{target_dir}' does not exist!")
        return

    print(f"\n--- Organizing Directory: {target_path.absolute()} ---")
    if dry_run:
        print("[DRY RUN MODE ENABLED - No files will actually be moved]\n")

    seen_hashes = {}
    duplicates_folder = target_path / "Duplicates"

    for file_item in target_path.iterdir():
        # Skip directories
        if file_item.is_dir():
            continue
        
        # Skip log file or script file
        if file_item.name in ["file_organiser.log", "file_organiser.py"]:
            continue

        # Check for duplicates using hash
        file_hash = get_file_hash(file_item)
        if file_hash in seen_hashes:
            print(f"[DUPLICATE DETECTED] '{file_item.name}' is same as '{seen_hashes[file_hash]}'")
            logging.info(f"Duplicate found: {file_item.name}")
            
            if not dry_run:
                duplicates_folder.mkdir(exist_ok=True)
                dest = duplicates_folder / file_item.name
                shutil.move(str(file_item), str(dest))
                print(f" -> Moved duplicate to '{duplicates_folder.name}/'")
            continue
        else:
            seen_hashes[file_hash] = file_item.name

        # Determine category folder based on extension
        ext = file_item.suffix.lower()
        target_category = "Others"
        for category, extensions in CATEGORY_MAPPING.items():
            if ext in extensions:
                target_category = category
                break

        dest_dir = target_path / target_category
        dest_file = dest_dir / file_item.name

        print(f"File: '{file_item.name}' -> Destination: '{target_category}/'")
        logging.info(f"Plan to move: {file_item.name} to {target_category}/")

        if not dry_run:
            dest_dir.mkdir(exist_ok=True)
            shutil.move(str(file_item), str(dest_file))
            print(f" -> Moved successfully!")

def main():
    parser = argparse.ArgumentParser(description="Automated File Organiser Toolkit")
    parser.add_argument("--path", type=str, default=".", help="Path of the directory to organize (Default: Current folder)")
    parser.add_argument("--dry-run", action="store_true", help="Preview moves without actually changing any files")
    
    args = parser.parse_args()
    organize_folder(args.path, dry_run=args.dry_run)

if __name__ == "__main__":
    main()