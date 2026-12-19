import requests

URL = "https://odre.opendatasoft.com/api/explore/v2.1/catalog/datasets/eco2mix-regional-tr"

response = requests.get(URL, params={"limit": 5}, timeout=10)
response.raise_for_status()
data = responses.json()

print("Total:", data["total_count"])