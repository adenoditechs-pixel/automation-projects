# Day 2: First Automation Script
# This script renames all files in a folder by adding "_backup" to their names.

import os

# Change this to the folder you want to test with
folder_path = "test_folder"

# Make sure the folder exists
if not os.path.exists(folder_path):
    os.makedirs(folder_path)
    # Create some sample files
    for i in range(3):
        with open(os.path.join(folder_path, f"file{i}.txt"), "w") as f:
            f.write("Sample content")

# Rename files
for filename in os.listdir(folder_path):
    old_path = os.path.join(folder_path, filename)
    name, ext = os.path.splitext(filename)
    new_filename = f"{name}_backup{ext}"
    new_path = os.path.join(folder_path, new_filename)
    os.rename(old_path, new_path)
    print(f"Renamed: {filename} → {new_filename}")

print("✅ All files renamed successfully!")
