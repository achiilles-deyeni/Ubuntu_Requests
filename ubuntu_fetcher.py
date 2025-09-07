import requests
import os
import hashlib
from urllib.parse import urlparse

def get_filename_from_url(url, default="downloaded_image.jpg"):
    """
    Extracts filename from URL. If none is found, returns a default filename.
    """
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    return filename if filename else default

def is_duplicate(content, save_dir):
    """
    Checks if an image with the same content already exists in the directory.
    Uses SHA256 hash of file content.
    """
    file_hash = hashlib.sha256(content).hexdigest()
    for fname in os.listdir(save_dir):
        with open(os.path.join(save_dir, fname), "rb") as f:
            existing_hash = hashlib.sha256(f.read()).hexdigest()
            if existing_hash == file_hash:
                return True
    return False

def fetch_image(url, save_dir="Fetched_Images"):
    """
    Downloads an image from a given URL and saves it to the specified directory.
    Handles errors and avoids duplicates.
    """
    try:
        # Create directory if it doesn't exist
        os.makedirs(save_dir, exist_ok=True)

        # Fetch with timeout and streaming
        headers = {"User-Agent": "UbuntuFetcher/1.0 (Respectful Image Fetcher)"}
        response = requests.get(url, timeout=10, headers=headers)
        response.raise_for_status()

        # Content type check
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"Skipped (not an image): {url}")
            return

        # Check duplicates
        if is_duplicate(response.content, save_dir):
            print(f"Duplicate skipped: {url}")
            return

        # Extract filename
        filename = get_filename_from_url(url)
        filepath = os.path.join(save_dir, filename)

        # If filename already exists, generate unique one
        base, ext = os.path.splitext(filename)
        counter = 1
        while os.path.exists(filepath):
            filepath = os.path.join(save_dir, f"{base}_{counter}{ext}")
            counter += 1

        # Save file
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"Successfully fetched: {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"Connection error for {url}: {e}")
    except Exception as e:
        print(f"An error occurred for {url}: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A mindful tool for collecting and sharing images\n")

    urls = input("Please enter image URLs (separated by spaces): ").split()

    for url in urls:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
