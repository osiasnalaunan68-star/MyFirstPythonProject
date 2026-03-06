import requests
from datetime import datetime

# Read websites
with open("sites.txt", "r") as file:
    sites = [line.strip() for line in file.readlines()]

# Log results
with open("log.txt", "a") as log:
    for site in sites:
        try:
            response = requests.get(site)
            status = "UP" if response.status_code == 200 else f"DOWN ({response.status_code})"
        except Exception as e:
            status = f"ERROR ({e})"
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log.write(f"{timestamp} - {site} is {status}\n")
        print(f"{timestamp} - {site} is {status}")
