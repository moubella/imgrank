import argparse
import csv
import os
from pathlib import Path

import piexif
from iptcinfo3 import IPTCInfo


SUPPORTED_EXTENSIONS = {".jpg", ".jpeg"}


def set_exif_data(image_path, title, subject, keywords):
    """Write EXIF metadata to a JPEG image."""
    try:
        exif_dict = piexif.load(image_path)
    except Exception:
        exif_dict = {"0th": {}, "Exif": {}, "GPS": {}, "1st": {}}

    # ImageDescription
    exif_dict["0th"][piexif.ImageIFD.ImageDescription] = title.encode("utf-8")

    # Windows-specific tags (visible in file properties)
    exif_dict["0th"][piexif.ImageIFD.XPTitle] = title.encode("utf-16le") + b"\x00\x00"
    exif_dict["0th"][piexif.ImageIFD.XPKeywords] = ", ".join(keywords).encode("utf-16le") + b"\x00\x00"
    exif_dict["0th"][piexif.ImageIFD.XPSubject] = subject.encode("utf-16le") + b"\x00\x00"
    exif_dict["0th"][piexif.ImageIFD.XPComment] = subject.encode("utf-16le") + b"\x00\x00"

    exif_bytes = piexif.dump(exif_dict)
    piexif.insert(exif_bytes, image_path)
    print(f"  [EXIF] title, subject, comments, tags written")


def set_iptc_data(image_path, title, subject, keywords):
    """Write IPTC metadata to a JPEG image."""
    try:
        info = IPTCInfo(image_path, force=True)
    except Exception as e:
        print(f"  [IPTC] Error: {e}")
        return

    info["object name"] = title
    info["caption/abstract"] = subject
    info["keywords"] = keywords

    info.save()

    # Remove backup file created by iptcinfo3
    backup = image_path + "~"
    if os.path.exists(backup):
        os.remove(backup)

    print(f"  [IPTC] title, subject, keywords written")


def load_keywords(keywords_path):
    """Load keywords from a text file (one keyword per line)."""
    with open(keywords_path, "r") as f:
        return [line.strip() for line in f if line.strip()]


def load_mapping(mapping_path):
    """Load per-image keywords from a CSV file. Each row: filename,keyword1,keyword2,..."""
    mapping = {}
    with open(mapping_path, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            if len(row) >= 2:
                filename = row[0].strip()
                keywords = [k.strip() for k in row[1:] if k.strip()]
                mapping[filename] = keywords
    return mapping


def process_images(folder_path, keywords):
    """Inject metadata into all JPEG images in a folder."""
    folder = Path(folder_path)
    image_files = sorted(
        f for f in folder.iterdir()
        if f.is_file() and f.suffix.lower() in SUPPORTED_EXTENSIONS
    )

    if not image_files:
        print(f"No JPEG images found in '{folder_path}'.")
        return

    print(f"\nFound {len(image_files)} image(s). Injecting metadata...\n")

    for image_file in image_files:
        image_path = str(image_file)
        title = image_file.stem.replace("-", " ")
        subject = title

        print(f"Processing: {image_file.name}")
        print(f"  Title: {title}")
        print(f"  Keywords: {len(keywords)} loaded")

        set_exif_data(image_path, title, subject, keywords)
        set_iptc_data(image_path, title, subject, keywords)
        print()

    print("Done! Metadata injected into all images.")


def process_images_with_mapping(folder_path, mapping):
    """Inject per-image metadata using a CSV mapping."""
    folder = Path(folder_path)

    for filename, keywords in mapping.items():
        image_file = folder / filename
        if not image_file.exists():
            print(f"Skipping: {filename} (not found)")
            continue

        image_path = str(image_file)
        title = image_file.stem.replace("-", " ")
        subject = title

        print(f"Processing: {filename}")
        print(f"  Title: {title}")
        print(f"  Keywords: {', '.join(keywords)}")

        set_exif_data(image_path, title, subject, keywords)
        set_iptc_data(image_path, title, subject, keywords)
        print()

    print("Done! Metadata injected per mapping.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="imgrank - Metadata Injector")
    parser.add_argument("--mapping", help="Path to a CSV mapping file (filename,keyword1,keyword2,...)")
    args = parser.parse_args()

    print("=== imgrank - Metadata Injector ===\n")

    if args.mapping:
        if not os.path.isfile(args.mapping):
            print(f"Error: '{args.mapping}' not found.")
            exit(1)
        mapping = load_mapping(args.mapping)
        print(f"Loaded mapping for {len(mapping)} image(s)")
        process_images_with_mapping(".", mapping)
    else:
        keywords_path = "keywords.txt"
        if not os.path.isfile(keywords_path):
            print(f"Error: '{keywords_path}' not found. Create it with one keyword per line.")
            exit(1)
        keywords = load_keywords(keywords_path)
        print(f"Loaded {len(keywords)} keyword(s)")
        process_images(".", keywords)
