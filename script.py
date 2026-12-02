import csv
import requests
import os
import time
from dotenv import load_dotenv
load_dotenv()

POLYGON_API_KEY = os.getenv("POLYGON_API_KEY")

LIMIT = 1000

url = f'https://api.massive.com/v3/reference/tickers?market=stocks&active=true&order=asc&limit={LIMIT}&sort=ticker&apiKey={POLYGON_API_KEY}'
response = requests.get(url)
tickers = []

data = response.json()
print(data.keys())
for ticker in data['results']:
    tickers.append(ticker)


while 'next_url' in data:
    print('requesting next page', data['next_url'])
    time.sleep(12)  # free tier = 5 calls/min
    response = requests.get(data['next_url'] + f'&apiKey={POLYGON_API_KEY}')
    data = response.json()

    if 'results' not in data:
        print('Unexpected response:', data)
        break

    for ticker in data['results']:
        tickers.append(ticker)

print(len(tickers))

FIELDS = ['ticker', 'name', 'market', 'locale', 'primary_exchange', 'type',
          'active', 'currency_name', 'cik', 'composite_figi', 'share_class_figi',
          'last_updated_utc']

with open('tickers.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=FIELDS, extrasaction='ignore')
    writer.writeheader()
    writer.writerows(tickers)

print('Written to tickers.csv')
