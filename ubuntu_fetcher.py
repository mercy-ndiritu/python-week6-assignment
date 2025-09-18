import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_image():
    
    url = input("Enter the image URL: ").strip()

   
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        
        response = requests.get(url, stream=True)
        response.raise_for_status()  

        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:  
            filename = f"image_{uuid.uuid4().hex}.jpg"

        save_path = os.path.join(save_dir, filename)

        
        with open(save_path, "wb") as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)

        print(f"✅ Image saved successfully: {save_path}")

    except requests.exceptions.MissingSchema:
        print("⚠️ Invalid URL. Please include http:// or https://")
    except requests.exceptions.HTTPError as e:
        print(f"⚠️ HTTP Error: {e}")
    except requests.exceptions.ConnectionError:
        print("⚠️ Connection error. Please check your internet connection.")
    except requests.exceptions.Timeout:
        print("⚠️ The request timed out. Try again later.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")

if __name__ == "__main__":
    fetch_image()
