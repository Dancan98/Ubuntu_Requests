import requests
import os
from urllib.parse import urlparse
import hashlib

def get_file_hash(content):
    """Generate MD5 hash of file content to identify duplicates."""
    return hashlib.md5(content).hexdigest()

def generate_filename(url, content):
    """Extract filename from URL or generate one based on hash."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename or '.' not in filename:
        # Use hash for unique name with .jpg extension
        file_hash = get_file_hash(content)
        filename = f"image_{file_hash}.jpg"
    return filename

def file_exists(filepath, content):
    """Check if a file with the same hash already exists."""
    if not os.path.exists(filepath):
        return False
    with open(filepath, 'rb') as f:
        existing_content = f.read()
    return get_file_hash(existing_content) == get_file_hash(content)

def fetch_image(url):
    try:
        headers = {
            'User-Agent': 'Ubuntu Image Fetcher - respectful client'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        content_type = response.headers.get('Content-Type', '')
        # Basic precaution: Only accept common image content types
        if not content_type.startswith('image/'):
            print(f"✗ Skipped URL (not an image): {url}")
            return

        filename = generate_filename(url, response.content)
        folder = "Fetched_Images"
        os.makedirs(folder, exist_ok=True)
        filepath = os.path.join(folder, filename)

        if file_exists(filepath, response.content):
            print(f"✓ Skipped duplicate image: {filename}")
            return

        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web")
    print("Enter one or multiple image URLs separated by commas.\n")

    urls = input("Please enter the image URL(s): ").strip()
    urls = [url.strip() for url in urls.split(",") if url.strip()]

    for url in urls:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
