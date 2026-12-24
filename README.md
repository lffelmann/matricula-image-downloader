# 📜 Matricula Image Downloader

A simple Python tool for downloading **full-resolution church book (matrika)** images from the  
**[Matricula Online](https://data.matricula-online.eu/)** archive.

This program automatically fetches the **correct image file** corresponding to a specific page  
(e.g., `?pg=13`) from a Matricula parish book URL.

---

## 📦 Installation

Install with [pipx](https://pipx.pypa.io/):

```bash
pipx install .
```

Or install in editable mode for development:

```bash
pipx install --editable .
```

To update after changing the source, reinstall:

```bash
pipx reinstall matricula-image-downloader
```

To uninstall:

```bash
pipx uninstall matricula-image-downloader
```

---

## ▶️ Usage

Run the installed CLI:

```bash
matricula-downloader
```

Alternatively, install the dependencies and run the script directly:

```bash
python -m pip install -r requirements.txt
python main.py
```

Then paste any Matricula page URL, for example:

```text
https://data.matricula-online.eu/de/oesterreich/wien-evang-dioezese-AB/wien-landstrae-pauluskirche/09-Taufe/?pg=13
```

You’ll then be asked to enter a filename (without extension).  
If you just press **Enter**, the default name `page_full.jpg` will be used.

Example session:

```text
=== Matricula Image Downloader ===
Enter Matricula detail URL (or 'exit' to quit): https://data.matricula-online.eu/de/oesterreich/wien/04-st-elisabeth/...
Enter output file name (default: page_full):
🔍 Fetching correct image URL...
🖼️ Found image: http://hosted-images.matricula-online.eu/images/matricula/NAS_Matricu...
📸 Downloading image from:
http://hosted-images.matricula-online.eu/images/matricula/NAS_Matricu...

|████████████████████████████████████████| 100.0%
✅ Saved as 'page_full.jpg'
```

You can download multiple pages in one session —  
just press **Enter** again when prompted to start a new download.

Type `exit` to quit the program.

---

## 🧱 Building an EXE (Windows)

To create a standalone `.exe` file that runs without Python:

```bash
pyinstaller --onefile --name "MatriculaDownloader" main.py
```

After building, run it using:

```bash
dist\MatriculaDownloader.exe
```

The console will remain open after each download so you can continue downloading more images.

---

## 🕍 About

This tool is designed for accessing **digitized parish books**  
from [Matricula Online](https://data.matricula-online.eu/).

It retrieves and decodes the hidden image links embedded in each parish book page,  
automatically identifies the correct image corresponding to the `?pg=` number,  
and downloads it in full resolution exactly as displayed in the Matricula viewer.
