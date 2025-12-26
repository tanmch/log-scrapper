import os
import shutil

namePath = ""

# Menggunakan os.walk(), lebih cepat
def albumManagement(direktori, target_folder=None, overwrite=False):
    moved = 0

    if target_folder is None:
        target_folder = direktori

    os.makedirs(target_folder, exist_ok=True)

    for r, d, f in os.walk(direktori):
       if r == target_folder:
           continue
       for file in f:
           if not file.lower().endswith((".jpg", "jpeg", ".png")):
               continue

           namePath = str(os.path.join(r, file))
           dirBaseName = os.path.basename(r)
           fileExt = os.path.splitext(file)[1].lower()
           newName = str(os.path.join(target_folder, f"{dirBaseName}{fileExt}"))

           if not overwrite and os.path.exists(newName):
                base = dirBaseName
                i = 1
                while True:
                    candidate = os.path.join(target_folder, f"{base} ({i}){fileExt}")
                    if not os.path.exists(candidate):
                        newName = candidate
                        break
                    i += 1

           try:
                shutil.move(namePath, newName)
                moved += 1
                print(f"Renamed: {namePath} to {newName} and moved successfully.")
           except Exception as e:
               print(f"Error renaming {namePath}: {e}")

    return moved

if __name__ == "__main__":
    albumManagement('/Volumes/J0404231117/')