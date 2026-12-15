import os
import json

for path in os.listdir():
    if path == "format_json.py":
        continue
    
    with open(path, "r") as f:
        data = json.load(f)
    
    with open(path, "w") as f:
        json.dump(data, f, indent=2)
