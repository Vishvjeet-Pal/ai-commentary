import os
import shutil

labels_folder = "data/labels/val"
images_folder = "images"
output_folder = "data/images/val"

os.makedirs(output_folder, exist_ok=True)

for file in os.listdir(labels_folder):
    if file.endswith(".txt"):
        # print(file)
        image_name = os.path.splitext(file)[0] + ".png"
        image_path = os.path.join(images_folder, image_name)
        # print(image_path)
        if os.path.exists(image_path):
            print(image_path)
            shutil.copy(image_path, os.path.join(output_folder, image_name))

print("Images copied successfully!")