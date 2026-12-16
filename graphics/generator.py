import requests
import json

#gets the data update from the leaderboard on the website
base_url = 'https://adventofcode.com/2026/leaderboard/private/view/5790574.json?view_key=95dd6803'

resp = requests.get(base_url).json()
completion_count = [0] * 12

for key, value in resp["members"]["5790574"]["completion_day_level"].items():
    print(key, value)
    completion_count[int(key) - 1] = len(value)

print(completion_count)

#build SVG




