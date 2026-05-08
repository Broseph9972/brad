import json
import os

def checkforjson():
    return os.path.isfile("list.json")

print(checkforjson())

if checkforjson() == False:
    with open("list.json", "w") as f:
        json.dump("penis penis penis penis",f)