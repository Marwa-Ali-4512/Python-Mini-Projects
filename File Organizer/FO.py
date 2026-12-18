
import os
import shutil

folder = r"C:\github\MiniProject\File Organizer\TestFiles"

file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".doc"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Audio": [".mp3", ".wav"],
    "Others": []
}

if os.path.isdir(folder):

    for filename in os.listdir(folder):
        file_path = os.path.join(folder, filename)

        if os.path.isfile(file_path):
            extension = os.path.splitext(filename)[1].lower()

            category = "Others"

            for folder_name, extensions in file_types.items():
                if extension in extensions:
                    category = folder_name
                    break

            destination = os.path.join(folder, category)
            os.makedirs(destination, exist_ok=True)

            shutil.move(file_path, os.path.join(destination, filename))

    print("Files organized successfully!")

else:
    print("Invalid folder path!")
