import os
from PIL import Image
from pathlib import Path

# List of valid image file extensions
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp", ".tiff", ".tif", ".gif"}

def is_image_file(filename):
    return any(filename.lower().endswith(ext) for ext in IMAGE_EXTENSIONS)

def get_image_resolution(filepath) -> tuple[int, int]:
    try:
        with Image.open(filepath) as img:
            return img.size  # (width, height)
    except Exception as e:
        raise AttributeError(f"Could not determine res for {filepath}, run `git lfs pull`!")

    
def is_ultrawide(res: tuple[int, int]) -> bool:
    return res[0] > 5000

def name_contains_resolution(full_path: Path, res: tuple[int, int]) -> bool:
    return str(res[0]) in full_path.name and str(res[1]) in full_path.name

def save_ultrawide(full_path):
    uw_path = Path("ultrawide")/full_path.parent/full_path.name
    uw_path.parent.mkdir(parents=True, exist_ok=True)
    full_path.rename(uw_path)

def append_resolution_to_name(full_path: Path, res: tuple[int, int]) -> Path:
    new_name= f"{full_path.stem}_{res[0]}x{res[1]}{full_path.suffix}"
    new_path = full_path.with_name(new_name)
    return new_path


def main():
    for root, dirs, files in os.walk("."):
        for file in files:
            if is_image_file(file):

                full_path = Path(os.path.join(root, file))

                res = get_image_resolution(full_path)

                new_path = full_path # filename already has resolution
                if not name_contains_resolution(full_path, res):
                    new_path = append_resolution_to_name(full_path, new_path)
                    full_path.rename(new_path) # rename file to contain resolution
                
                if is_ultrawide(res):
                    save_ultrawide(full_path=new_path)

if __name__ == "__main__":
    main()
