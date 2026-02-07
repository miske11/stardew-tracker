import json

crops_data = None
items_data = None

seed_keys = []
crop_keys = []

crops = []

with open("data/crops.json") as crops_file:
    crops_data = json.load(crops_file)
    for key in crops_data.keys():
        crop_keys.append(crops_data[key]["HarvestItemId"])


with open("data/objects.json") as objects_file:
    items_data = json.load(objects_file)
    for key, value in items_data.items():
        if key in crop_keys:
            crops.append(value)
