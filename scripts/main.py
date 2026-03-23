# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "requests<3",
# ]
# ///

#run script with command from bash: uv add --script main.py 'requests<3'
import requests
import re
import os
from urllib.parse import urljoin, urlparse

TARGET_URL = "link"


def fetch_page(url):
    response = requests.get(url)
    response.raise_for_status()
    return response.text


def extract_image_urls(html, base_url):
    img_tags = re.findall(r'<img[^>]+class=["\'][^"\']*fixed-ratio-content[^"\']*["\'][^>]*>', html, re.IGNORECASE)
    srcs = []
    for tag in img_tags:
        src_match = re.search(r'src=["\']([^"\']+)["\']', tag, re.IGNORECASE)
        if src_match:
            raw_url = src_match.group(1)
            try:
                full_url = urljoin(base_url, raw_url)
                srcs.append(full_url)
            except Exception:
                pass
    return srcs


def download_image(img_url, filename):
    try:
        response = requests.get(img_url, stream=True)
        if response.status_code == 200:
            with open(filename, 'wb') as f:
                for chunk in response.iter_content(1024):
                    f.write(chunk)
        else:
            print(f"Failed to download: {img_url}")
    except Exception as e:
        print(f"Error downloading {img_url}: {e}")


def main():
    print(f"Fetching: {TARGET_URL}")
    try:
        html = fetch_page(TARGET_URL)
        img_urls = extract_image_urls(html, TARGET_URL)
        print(f"Found {len(img_urls)} images.")

        for i, img_url in enumerate(img_urls):
            path = urlparse(img_url).path
            ext = os.path.splitext(path)[1] or '.jpg'
            filename = f"image-{i + 1}{ext}"
            print(f"Downloading: {img_url} -> {filename}")
            download_image(img_url, filename)

        print("All images downloaded.")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
