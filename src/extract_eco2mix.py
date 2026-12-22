import requests

# ------------------------------
# 1 - Connexion à l'API
# ------------------------------

URL = "https://odre.opendatasoft.com/api/explore/v2.1/catalog/datasets/eco2mix-regional-tr/records"

response = requests.get(URL, params={"limit": 10}, timeout=10)
response.raise_for_status()
data = response.json()

print("Total:", data["total_count"])
for entry in data["results"]:
    print(entry["libelle_region"], entry["date"], entry["heure"], entry["consommation"])

# -------------------------------
# 2 - Pagination des requêtes API
# -------------------------------

offset = 0
all_entry = []

while True:
    r = requests.get(URL, params={
        "limit": 100,
        "where": "date_heure >= now(days = -1)",
        "offset": offset}, timeout = 10)
        
    print(r.url)

    r.raise_for_status()
    page = r.json()["results"]
    if not page:
        break

    all_entry.extend(page)
    offset += 100

print(len(all_entry))
    
# Exemple : compter les magasins uniques dans des ventes
region = {r["libelle_region"] for r in all_entry}   # set = valeurs uniques region
date_heure = {d["date_heure"] for d in all_entry}   # set = valeurs uniques region

print(f"Region:{ len(region)} et nombre de 1/4 d'heure : {len(date_heure)}") 


# Exemple sur des commandes
ville= [c for c in commandes if c["ville"] == "Lyon"]
for c in commandes_lyon[-5:]:
    print(c["heure"], c["montant"])