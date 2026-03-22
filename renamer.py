import os
from pathlib import Path

from PIL import Image


SUPPORTED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".tiff", ".tif"}


def convert_to_jpeg(image_path):
    """Convert a non-JPEG image to JPEG."""
    img = Image.open(image_path)
    if img.mode in ("RGBA", "P"):
        img = img.convert("RGB")

    jpeg_path = str(Path(image_path).with_suffix(".jpg"))
    img.save(jpeg_path, "JPEG", quality=95)
    print(f"  [CONVERT] {image_path} -> {jpeg_path}")

    if jpeg_path != image_path:
        os.remove(image_path)

    return jpeg_path


def rename_image(image_path, keywords):
    """Rename image file to keyword1-keyword2-keywordn.jpg"""
    folder = Path(image_path).parent
    new_name = "-".join(keywords) + ".jpg"
    new_path = folder / new_name

    os.rename(image_path, str(new_path))
    print(f"  [RENAME] {Path(image_path).name} -> {new_name}")
    return str(new_path)


def process_folder(folder_path):
    """Process all images in a folder: convert to JPEG and rename with keywords."""
    folder = Path(folder_path)
    image_files = sorted(
        f for f in folder.iterdir()
        if f.is_file() and f.suffix.lower() in SUPPORTED_EXTENSIONS
    )

    if not image_files:
        print(f"No supported images found in '{folder_path}'.")
        return

    print(f"\nFound {len(image_files)} image(s).\n")

    for image_file in image_files:
        image_path = str(image_file)
        print(f"Image: {image_file.name}")

        # Convert to JPEG if needed
        if image_file.suffix.lower() not in {".jpg", ".jpeg"}:
            image_path = convert_to_jpeg(image_path)

        # Ask for keywords for this image
        raw = input("  Enter keywords (format: keyword1-keyword2-keywordn): ").strip()
        if not raw:
            print("  Skipped.\n")
            continue

        keywords = [k.strip() for k in raw.split("-") if k.strip()]
        rename_image(image_path, keywords)
        print()

    print("Done! All images renamed.")


if __name__ == "__main__":
    print("=== imgrank - Image Renamer ===\n")
    process_folder(".")
