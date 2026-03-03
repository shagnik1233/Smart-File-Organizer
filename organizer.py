import os
import shutil

# ==============================
# Configuration
# ==============================

file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Music": [".mp3", ".wav"],
}

dry_run = False  # Change to True if you want preview mode


# ==============================
# Helper Function
# ==============================

def move_file_safely(source_path, destination_folder, filename):
    base_name, extension = os.path.splitext(filename)
    destination_path = os.path.join(destination_folder, filename)

    counter = 1
    while os.path.exists(destination_path):
        new_name = f"{base_name}_{counter}{extension}"
        destination_path = os.path.join(destination_folder, new_name)
        counter += 1

    if not dry_run:
        shutil.move(source_path, destination_path)
        print(f"Moved: {filename} → {destination_folder}")
    else:
        print(f"[DRY RUN] Would move: {filename} → {destination_folder}")


# ==============================
# Main Logic
# ==============================

def organize_files(folder_path):
    if not os.path.exists(folder_path):
        print("Invalid folder path!")
        return

    for file in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file)

        if os.path.isfile(file_path):
            file_ext = os.path.splitext(file)[1].lower()
            moved = False

            for category, extensions in file_types.items():
                if file_ext in extensions:
                    category_folder = os.path.join(folder_path, category)
                    os.makedirs(category_folder, exist_ok=True)

                    move_file_safely(file_path, category_folder, file)
                    moved = True
                    break

            if not moved:
                others_folder = os.path.join(folder_path, "Others")
                os.makedirs(others_folder, exist_ok=True)
                move_file_safely(file_path, others_folder, file)

    print("\nOrganization Complete.")


# ==============================
# Entry Point
# ==============================

if __name__ == "__main__":
    source_folder = input("Enter the folder path to organize: ").strip('"')
    try:
        organize_files(source_folder)
    except Exception as e:
        print(f"Unexpected Error: {e}")