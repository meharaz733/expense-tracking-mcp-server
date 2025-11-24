import os
import json

FILE_PATH = os.path.join(os.path.dirname(__file__), 'categories.json')

def categories():
    with open(FILE_PATH, 'r', encoding="utf-8") as f:
        return json.load(f)
    
# print(categories())
