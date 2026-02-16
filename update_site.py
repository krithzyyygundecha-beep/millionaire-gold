import os
import json

CATEGORIES = [
    "Short Mangalsutra", "Short Fancy Mangalsutra", "Long Mangalsutra", 
    "GB Mangalsutra", "Rose Gold Mangalsutra", "Antique Mangalsutra", 
    "Rajkot Wati", "Meena Wati", "Meena Pendants", "Pendants"
]

def update_inventory():
    inventory = []
    base_dir = "images"

    for cat in CATEGORIES:
        folder_name = cat.replace(" ", "_")
        folder_path = os.path.join(base_dir, folder_name)
        
        if os.path.exists(folder_path):
            for file in os.listdir(folder_path):
                if file.lower().endswith(('.png', '.jpg', '.jpeg')):
                    # This treates every single image as its own product card
                    product_title = file.split('.')[0].replace('_', ' ').title()
                    inventory.append({
                        "title": product_title,
                        "cat": cat,
                        "images": [f"images/{folder_name}/{file}"]
                    })

    with open('inventory.js', 'w') as f:
        f.write(f"const inventory = {json.dumps(inventory, indent=4)};")
    print(f"Success! {len(inventory)} total images added to inventory.js")

if __name__ == "__main__":
    update_inventory()
