# Lebih lambat
from pathlib import Path

def list_files(directory):
    p = Path(directory)
    for file in p.rglob('*.jpg'):
        print(file)

if __name__ == "__main__":
    list_files('/Volumes/J0404231117/')