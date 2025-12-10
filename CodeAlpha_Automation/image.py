import os
import shutil

src = "images_source"
dest = "images_destination"

def move_jpg_files():
    if not os.path.exists(dest):
        os.makedirs(dest)

    for file in os.listdir(src):
        if file.endswith(".jpg"):
            shutil.move(os.path.join(src, file), os.path.join(dest, file))
            print("Moved:", file)

    print("\n✔️ All JPG files moved successfully!")

if __name__ == "__main__":
    move_jpg_files()
