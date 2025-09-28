import os
import zipfile
import json
from datetime import datetime

# Create directory structure
os.makedirs('restaurant-pos-app', exist_ok=True)
os.makedirs('restaurant-pos-app/css', exist_ok=True)
os.makedirs('restaurant-pos-app/js', exist_ok=True)
os.makedirs('restaurant-pos-app/icons', exist_ok=True)
os.makedirs('restaurant-pos-app/data', exist_ok=True)
os.makedirs('restaurant-pos-app/pages', exist_ok=True)

# Create manifest.json for PWA
manifest = {
    "name": "Restaurant POS System",
    "short_name": "RestaurantPOS",
    "description": "Complete Restaurant Point of Sale System with offline capabilities",
    "start_url": "/",
    "display": "standalone",
    "background_color": "#ffffff",
    "theme_color": "#4f46e5",
    "orientation": "landscape-primary",
    "icons": [
        {
            "src": "icons/icon-192.png",
            "sizes": "192x192",
            "type": "image/png"
        },
        {
            "src": "icons/icon-512.png", 
            "sizes": "512x512",
            "type": "image/png"
        }
    ],
    "categories": ["business", "productivity"],
    "screenshots": []
}

with open('restaurant-pos-app/manifest.json', 'w') as f:
    json.dump(manifest, f, indent=2)

print("Created manifest.json for PWA")