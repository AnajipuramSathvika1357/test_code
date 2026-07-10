import os
import shutil
import json

# Folder to organize
SOURCE_FOLDER = input("Enter folder path: ")

# Categories
categories = {
    ".jpg": "Images",
    ".png": "Images",
    ".jpeg": "Images",
    ".pdf": "PDF",
    ".docx": "Documents",
    ".txt": "Documents",
    ".mp3": "Music",
    ".mp4": "Videos"
}

report = {}

for file in os.listdir(SOURCE_FOLDER):

    file_path = os.path.join(SOURCE_FOLDER, file)

    if os.path.isfile(file_path):

        extension = os.path.splitext(file)[1].lower()

        folder = categories.get(extension, "Others")

        destination = os.path.join(SOURCE_FOLDER, folder)

        os.makedirs(destination, exist_ok=True)

        shutil.move(file_path, os.path.join(destination, file))

        report[folder] = report.get(folder, 0) + 1

with open("report.json", "w") as f:
    json.dump(report, f, indent=4)

print("Files Organized Successfully!")
print("Report Saved as report.json")
