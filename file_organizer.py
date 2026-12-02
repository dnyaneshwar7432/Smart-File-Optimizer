import os
import shutil

file_types = {
    "Images": [".jpg", ".png", ".jpeg"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv"],
    "Music": [".mp3", ".wav"]
}


def organize_files(folder):

    for file in os.listdir(folder):

        file_path = os.path.join(folder, file)

        if os.path.isfile(file_path):

            extension = os.path.splitext(file)[1].lower()

            moved = False

            for category, extensions in file_types.items():

                if extension in extensions:

                    category_folder = os.path.join(folder, category)

                    os.makedirs(category_folder, exist_ok=True)

                    shutil.move(
                        file_path,
                        os.path.join(category_folder, file)
                    )

                    print(f"Moved {file} → {category}")
                    moved = True
                    break

            if not moved:
                print(f"Skipped: {file}")


path = input("Enter folder path: ")
organize_files(path)