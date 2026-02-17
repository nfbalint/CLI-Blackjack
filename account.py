import json

with open("stats.json", "r") as file:
    data = json.load(file)
    
USERNAME = data.get("name")

def read_chips():
    try:
        with open("stats.json", "r") as file:
            data = json.load(file)
            return data.get("chips")
    except FileNotFoundError:
        return 0
    
def write_chips(chips):
    with open("stats.json", "r") as file:
        data = json.load(file)
        data["chips"] = chips
    with open("stats.json", "w") as file:
        json.dump(data, file, indent=4)

