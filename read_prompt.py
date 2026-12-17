
import json

# Read JSON file
with open("tamil_prompt.json", "r") as file:
    prompt_data = json.load(file)

# Display project information
print("PROJECT:", prompt_data["project"])
print("SUBJECT:", prompt_data["subject"])
print("LOCATION:", prompt_data["setting"]["place"])
print("YEAR:", prompt_data["setting"]["era"])
print("TIME:", prompt_data["setting"]["time_of_day"])
print("CAMERA:", prompt_data["camera"]["shot"])
print("STYLE:", prompt_data["style"])
