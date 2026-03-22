# imgrank

Bulk rename and inject IPTC/EXIF metadata into images.

---


## Windows

### Setup

1. Download and install Python 3.12+ from https://www.python.org/downloads/
   - **Check the box** "Add Python to PATH" during installation
2. Open Command Prompt and run:

```bash
git clone <repo-url>
cd imgrank
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### Usage

#### 1. Add your images

Place your product images (JPG, PNG, WEBP, TIFF) in the project folder.

#### 2. Edit keywords

Open `keywords.txt` and replace the sample keywords with your own (one per line).

#### 3. Activate the virtual environment

Run this every time you open a new terminal:

```bash
.venv\Scripts\activate
```

#### 4. Run the renamer

```bash
python renamer.py
```

For each image, type keywords separated by dashes (e.g. `keyword1-keyword2-keyword3`). The image is renamed to `keyword1-keyword2-keyword3.jpg`. Press Enter to skip an image.

#### 5. Run the injector

```bash
python injector.py
```

Reads `keywords.txt` and writes metadata (title, subject, comments, tags) into every JPEG in the folder. Runs automatically.

#### 6. Verify the metadata

Right-click the image > Properties > Details


## MacOS

### Setup

1. Download and install Python 3.12+ from https://www.python.org/downloads/
2. Open Terminal and run:

```bash
git clone <repo-url>
cd imgrank
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Usage

#### 1. Add your images

Place your product images (JPG, PNG, WEBP, TIFF) in the project folder.

#### 2. Edit keywords

Open `keywords.txt` and replace the sample keywords with your own (one per line).

#### 3. Activate the virtual environment

Run this every time you open a new terminal:

```bash
source .venv/bin/activate
```

#### 4. Run the renamer

```bash
python renamer.py
```

For each image, type keywords separated by dashes (e.g. `keyword1-keyword2-keyword3`). The image is renamed to `keyword1-keyword2-keyword3.jpg`. Press Enter to skip an image.

#### 5. Run the injector

```bash
python injector.py
```

Reads `keywords.txt` and writes metadata (title, subject, comments, tags) into every JPEG in the folder. Runs automatically.

#### 6. Verify the metadata

Right-click the image > Get Info > More Info

Or with exiftool:
```bash
exiftool my-image.jpg
```

## Per-image keywords with mapping.csv

Instead of applying the same keywords to all images, you can assign specific keywords to each image.

#### 1. Create a `mapping.csv` file

Each row is: filename, then its keywords.

```
image1.jpg,keyword1,keyword2
image2.jpg,keyword3
image3.jpg,keyword4,keyword5,keyword6
```

#### 2. Run the injector with the mapping

```bash
python injector.py --mapping mapping.csv
```

Each image gets only its own keywords. No shared `keywords.txt` needed in this mode.

---

## How it works

1. **renamer.py** — Converts images to JPEG and renames them with your keywords (`keyword1-keyword2-keywordn.jpg`)
2. **injector.py** — Reads `keywords.txt` and injects EXIF/IPTC metadata (title, subject, comments, tags) into each image, using the filename as the title
3. **injector.py --mapping mapping.csv** — Reads `mapping.csv` and injects per-image keywords instead of using `keywords.txt`
