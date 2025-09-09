import os
from urllib.parse import urlparse
import hashlib
import requests

DOWNLOAD_DIR = "Fetched_images"

def download_image(url: str, downloaded_hashes: set) -> None:
    """Function download image from URLs submitted by the user"""

    print(f"\nAttemptiong to download images from: {url}")
    try:
        response = requests.get(url, timeout=15) # Prevent hanging connections
        response.raise_for_status() # Raises exception for bad HTTP codes

        # Check headers for Content-Type and Content-Length
        content_type = response.headers.get("Content-Type", "image/jpeg")
        content_length = int(response.headers.get("Content-Length", 0))

        # Check if content is an image and is not too large
        if "image" not in content_type:
            print(f"✗ Skipping {url}: URL does not point to an image. URL Content-Type is '{content_type}'")
            return
        if content_length > 10 * 1024 *1024: # 10MB limit
            print(f"✗ Skipping {url}: File too large! ({content_length} bytes).")
            return

        # Check duplicate using image hash
        image_hash = hashlib.sha256(response.content).hexdigest()
        if image_hash in downloaded_hashes:
            print(f"✗ Skipping {url}: This is a duplicate image.")
            return
        
        # Extract filename from url
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:
            # Fallback name if url does not contain image name
            filename = "downloaded.jpg"

        # Save the image
        filepath = os.path.join(DOWNLOAD_DIR, filename)
        with open(filepath, 'wb') as f:
            f.write(response.content)
        
        # Add hash to set of downloaded images
        downloaded_hashes.add(image_hash)
        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        print("\nConnection strengthened. Community enriched.")
    except requests.exceptions.Timeout as e:
        print(f"The request timed out. {e}")
    except requests.exceptions.HTTPError as e:
        print(f"HTTP error occured: {e}")
    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")


def main():
    """Main functon get multiple urls from user and download image"""

    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    print("Please enter image URLs, separated by a comma.\n")
    # Get URLs from user
    input_urls = input("> ").strip()
    if not input_urls:
        print("No URLs provided.")
        return
    
    # Split the input string into a list of URLs
    urls = [url.strip() for url in input_urls.split(',') if url.strip()]

    # Create directory if it doesn't exist
    os.makedirs("Fetched_Images", exist_ok=True)

    # Use a set to store hashes of downloaded images fro efficient duplicate set
    downloaded_hashes = set()

    for url in urls:
        download_image(url, downloaded_hashes)

if __name__ == "__main__":
    main()
# 