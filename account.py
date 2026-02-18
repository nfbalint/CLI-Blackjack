import json

def print_stats():
    with open("stats.json", "r") as file:
            data = json.load(file)
            for key in data:
                value = data.get(f"{key}")
                print(f"{key}: {value}")

def get_username():
    with open("stats.json", "r") as file:
        data = json.load(file)
        username = data.get("name")
        return username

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

