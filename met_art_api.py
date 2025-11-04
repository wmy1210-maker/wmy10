# 🖼️ The MET Artwork Explorer (Open API Demo)
# Arts and Advanced Big Data – Week 10
# Prof. Jahwan Koo / Sungkyunkwan University

import requests
import random
from PIL import Image
from io import BytesIO
import matplotlib.pyplot as plt

# 1️⃣ Search Function
def search_artworks(keyword, max_results=5):
    """
    Search artworks from The MET Open API using a keyword.
    """
    search_url = "https://collectionapi.metmuseum.org/public/collection/v1/search"
    params = {"q": keyword}
    response = requests.get(search_url, params=params)
    data = response.json()

    if data["total"] == 0:
        print("❌ No artworks found. Try another keyword.")
        return []

    print(f"✅ Found {data['total']} artworks related to '{keyword}'.")
    return data["objectIDs"][:max_results]

# 2️⃣ Get Artwork Info
def get_artwork_info(object_id):
    """
    Retrieve artwork detail by object ID.
    """
    obj_url = f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{object_id}"
    res = requests.get(obj_url)
    return res.json()

# 3️⃣ Display Artworks
def display_artworks(keyword):
    object_ids = search_artworks(keyword)

    if not object_ids:
        return

    for obj_id in object_ids:
        info = get_artwork_info(obj_id)

        title = info.get("title", "Untitled")
        artist = info.get("artistDisplayName", "Unknown")
        year = info.get("objectDate", "N/A")
        dept = info.get("department", "N/A")
        img_url = info.get("primaryImageSmall", "")

        print(f"\n🎨 {title} — {artist} ({year})")
        print(f"Department: {dept}")

        if img_url:
            try:
                img = Image.open(BytesIO(requests.get(img_url).content))
                plt.imshow(img)
                plt.axis("off")
                plt.show()
            except:
                print("(Image unavailable)")
        else:
            print("(No image)")

# 4️⃣ Run Example
display_artworks("van gogh")

# 🔁 Bonus: random art
def random_art():
    res = requests.get("https://collectionapi.metmuseum.org/public/collection/v1/objects")
    ids = res.json()["objectIDs"]
    rid = random.choice(ids)
    info = get_artwork_info(rid)
    print(f"\n🖼️ Random Artwork: {info.get('title', 'Untitled')}")
    print(f"Artist: {info.get('artistDisplayName', 'Unknown')}")
    print(f"Year: {info.get('objectDate', 'N/A')}")

    if info.get("primaryImageSmall"):
        img = Image.open(BytesIO(requests.get(info["primaryImageSmall"]).content))
        plt.imshow(img)
        plt.axis("off")
        plt.show()

# Uncomment to test:
# random_art()
