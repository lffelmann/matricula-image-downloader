import re
import sys
import base64
import requests
from urllib.parse import urlparse, parse_qs

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127 Safari/537.36"
    ),
    "Referer": "https://data.matricula-online.eu/",
}


def decode_urlsafe_base64(data: str) -> str:
    """Fix and decode Matricula's URL-safe base64 strings."""
    data = data.replace("-", "+").replace("_", "/")
    padding = len(data) % 4
    if padding:
        data += "=" * (4 - padding)
    return base64.b64decode(data).decode("utf-8")


def get_correct_image_url(detail_url: str) -> str:
    """Fetch Matricula page, decode all images, and return the one matching ?pg=N."""
    r = requests.get(detail_url, headers=HEADERS)
    r.raise_for_status()

    html = r.text
    entries = re.findall(r'/image/([A-Za-z0-9_\-]+)', html)
    if not entries:
        raise RuntimeError("❌ No image data found on the page.")

    # Extract ?pg=N (default 1)
    parsed = urlparse(detail_url)
    page_num = int(parse_qs(parsed.query).get("pg", [1])[0])

    decoded_urls = []
    for e in entries:
        try:
            decoded_urls.append(decode_urlsafe_base64(e))
        except Exception:
            pass

    if page_num > len(decoded_urls):
        raise RuntimeError(f"❌ Page number {page_num} exceeds image count ({len(decoded_urls)}).")

    correct_img_url = decoded_urls[page_num - 1]
    return correct_img_url


def download_image(img_url: str, output_path: str):
    """Download the image and show progress bar."""
    print(f"📸 Downloading image from:\n{img_url}\n")
    r = requests.get(img_url, headers=HEADERS, stream=True)
    r.raise_for_status()

    total = int(r.headers.get("content-length", 0))
    chunk_size = 8192
    done = 0

    with open(output_path, "wb") as f:
        for chunk in r.iter_content(chunk_size=chunk_size):
            if not chunk:
                continue
            f.write(chunk)
            done += len(chunk)
            progress_bar(done, total)

    print(f"\n✅ Saved as '{output_path}'")


def progress_bar(progress, total, length=40):
    """Render a simple progress bar."""
    if total == 0:
        return
    percent = (progress / total) * 100
    filled = int(length * progress // total)
    bar = "█" * filled + "-" * (length - filled)
    sys.stdout.write(f"\r|{bar}| {percent:5.1f}%")
    sys.stdout.flush()


def main():
    while True:
        print("\n=== Matricula Image Downloader ===")
        detail_url = input("Enter Matricula detail URL (or 'exit' to quit): ").strip()
        if not detail_url or detail_url.lower() == "exit":
            print("👋 Exiting...")
            break

        file_name = input("Enter output file name (default: page_full): ").strip() or "page_full"
        if not file_name.lower().endswith(".jpg"):
            file_name += ".jpg"

        try:
            print("🔍 Fetching correct image URL...")
            img_url = get_correct_image_url(detail_url)
            print("🖼️ Found image:", img_url)
            download_image(img_url, file_name)
        except Exception as e:
            print(f"\n❌ Error: {e}")

        input("\nPress Enter to start a new download or type Ctrl+C to exit...")


if __name__ == "__main__":
    main()
