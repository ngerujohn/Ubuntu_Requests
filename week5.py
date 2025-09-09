import os
import requests
from urllib.parse import urlparse
import uuid

def download_image():
    # Prompt user for image URL
    image_url = input("Enter the image URL: ")

    # Directory to save images
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        # Send GET request
        response = requests.get(image_url, timeout=10)
        response.raise_for_status()  # Raise HTTPError for bad responses

        # Extract filename from URL or generate one
        parsed_url = urlparse(image_url)
        filename = os.path.basename(parsed_url.path)

        if not filename or '.' not in filename:
            # Generate unique filename if none found
            filename = f"image_{uuid.uuid4().hex}.jpg"

        # Full path for saving image
        file_path = os.path.join(save_dir, filename)

        # Save image in binary mode
        with open(file_path, 'wb') as f:
            f.write(response.content)

        print(f"Image successfully downloaded and saved as: {file_path}")

    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    except requests.exceptions.ConnectionError:
        print("Error: Failed to establish a connection.")
    except requests.exceptions.Timeout:
        print("Error: The request timed out.")
    except Exception as err:
        print(f"An unexpected error occurred: {err}")

if __name__ == "__main__":
    download_image()
