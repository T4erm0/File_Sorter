import os
from pathlib import Path
import shutil


#Get the file they want to organize
directory_path = Path(input("Full File Directory Path: "))

os.chdir(directory_path)

for file in directory_path.iterdir():
    if file.is_file():
        extension = file.suffix.lstrip('.') #Make '.jpg' -> 'jpg'
        target_dir = directory_path / f"{extension}"

        target_dir.mkdir(exist_ok=True)

        try:
           shutil.move(file, target_dir)
        except:
            print(f"Could not move {file} to {target_dir}")