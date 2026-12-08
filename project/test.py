import requests
raceYear = 2026
raceRound = 10
version = "1.0.0"

url = f"http://api.jolpi.ca/ergast/f1/{raceYear}/{raceRound}/results/"
res = requests.get(url, headers={"User-Agent": f"F1_summary/{version}"})
print(res.text)


