import os
from PIL import Image
from pathlib import Path

# List of valid image file extensions
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp", ".tiff", ".tif", ".gif"}

def is_image_file(filename):
    return any(filename.lower().endswith(ext) for ext in IMAGE_EXTENSIONS)

def get_image_resolution(filepath) -> tuple[int, int] | None:
    try:
        with Image.open(filepath) as img:
            return img.size  # (width, height)
    except Exception as e:
        return None

def main():
    for root, dirs, files in os.walk("."):
        for file in files:
            if is_image_file(file):

                full_path = Path(os.path.join(root, file))

                res = get_image_resolution(full_path)


                if res[0] > 5000:
                    uw_path = Path("ultrawide")/full_path.parent/full_path.name
                    uw_path.parent.mkdir(parents=True, exist_ok=True)
                    full_path.rename(uw_path)

                    
                # if not res:
                #     print(f"ERROR! {full_path}, {res=}")
                #     continue
                # if str(res[0]) in full_path.name and str(res[1]) in full_path.name:
                #     print(f"Resolution exists {full_path}!")
                #     continue
                # new_name= f"{full_path.stem}_{res[0]}x{res[1]}{full_path.suffix}"
                # new_path = full_path.with_name(new_name)
                
                # full_path.rename(new_path)
                # print(f"Renamed: {full_path} --> {new_path}")
                #if res:
                #    print(f"{full_path}: {res[0]}x{res[1]}")
                #else:
                #    print(f"{full_path}: Unable to read resolution")

if __name__ == "__main__":
    main()
