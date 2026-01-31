import os
import requests
from urllib.parse import urlparse

# 1. Image folder path
IMAGE_FOLDER = r"\\10.1.21.11\d\Order_Images"

# 2. API URL
API_URL = "http://10.1.21.160:7004/Vue1512Fprstobe1/"

# 3. Get API data
response = requests.get(API_URL)
data = response.json()   # assuming API returns list of records

# 4. Folder la irukura images list (lowercase)
folder_images = set(f.lower() for f in os.listdir(IMAGE_FOLDER))

# 5. Result lists
available_images = set()
missing_images = set()

# 6. Loop API records
for item in data:
    filnam_url = item.get("filnam", "")
    if filnam_url:
        filename = os.path.basename(urlparse(filnam_url).path)
        filename_lower = filename.lower()  # case-insensitive check

        if filename_lower in folder_images:
            available_images.add(filename)
        else:
            missing_images.add(filename)

# 7. Summary
total_images = len(data)
print("📊 Summary:")
print("Total Images in API:", total_images)
print("Available Images:", len(available_images))
print("Missing Images:", len(missing_images))

# 8. Arrays
print("\n✅ Available Images Array:")
print(list(available_images))

print("\n❌ Missing Images Array:")
print(list(missing_images))
