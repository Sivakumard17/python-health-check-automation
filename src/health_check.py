import requests
import time
import json
import logging

# Setup logging
logging.basicConfig(filename='../logs/health.log', level=logging.INFO)

# Load config
with open('../config/config.json') as f:
    config = json.load(f)

URLS = config["urls"]

def check_service(url):
    try:
        response = requests.get(url, timeout=3)
        if response.status_code == 200:
            logging.info(f"{url} is UP")
            print(f"{url} is UP")
        else:
            logging.warning(f"{url} is DOWN")
            print(f"{url} is DOWN")
    except Exception as e:
        logging.error(f"{url} failed: {e}")
        print(f"{url} failed: {e}")

while True:
    for url in URLS:
        check_service(url)
    time.sleep(10)
