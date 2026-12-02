import json

with open("clean_data/results.json") as json_file:
    results = json.load(json_file)

medal_count_2004 = results["2004"]
print(f"2004 Medal Count:")
print(f"Country: {medal_count_2004['country']}")
print(f"Gold: {medal_count_2004['gold']}")
print(f"Silver: {medal_count_2004['silver']}")
print(f"Bronze: {medal_count_2004['bronze']}")
print(f"Total: {medal_count_2004['total']}")
