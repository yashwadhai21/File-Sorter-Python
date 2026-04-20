# file_sorter.py  
import os

# Set target folder path
current_folder = os.getcwd()
my_folder_path = os.path.join(current_folder, "my_folder")

# Define extension-folder mapping
extension_to_folder = {
    ".txt": "text_only",
    ".png": "png_only",
    ".jpg": "jpg_only",
    ".docx": "docx_only"
}

# Create subfolders if not exist
for folder in extension_to_folder.values():
    folder_path = os.path.join(my_folder_path, folder)
    os.makedirs(folder_path, exist_ok=True)

# Show files before sorting
print("Files before sorting:", [f for f in os.listdir(my_folder_path) if os.path.isfile(os.path.join(my_folder_path, f))])

# Sort files by extension
for file_name in os.listdir(my_folder_path):
    file_path = os.path.join(my_folder_path, file_name)

    if os.path.isfile(file_path):
        file_ext = os.path.splitext(file_name)[1].lower()
        
        if file_ext in extension_to_folder:
            destination_dir = os.path.join(my_folder_path, extension_to_folder[file_ext])
            new_path = os.path.join(destination_dir, file_name)

            if file_path != new_path:
                os.rename(file_path, new_path)
        else:
            print(f"[!] Skipped: {file_name} (unknown extension)")

# Show files after sorting
print("Files after sorting:", [f for f in os.listdir(my_folder_path) if os.path.isfile(os.path.join(my_folder_path, f))])
