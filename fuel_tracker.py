# Coding Challenge - SVA
# Autor: Fatemeh (Makima) Gorzin
# Datum: April 2026
# Datenquelle: Tankerkoenig API (https://creativecommons.tankerkoenig.de)

import requests
from datetime import date, timedelta

# --------------------------------------------------
# Konfiguration
# --------------------------------------------------

API_KEY = "YOUR_API_KEY_HERE"  # Replace with your Tankerkoenig API key
BASE_URL = "https://creativecommons.tankerkoenig.de/json/list.php"

# --------------------------------------------------
# Frage 1: Suedlichste Tankstelle Deutschlands
# --------------------------------------------------

# Deutschland liegt zwischen Breitengrad 47 und 55
# Die suedlichste Tankstelle hat den kleinsten Breitengrad (lat)

# Deutschland's suedlichster Punkt liegt nahe Oberstdorf (~47.27N, 10.18E)
# Wir suchen dort mit dem maximalen Radius von 50km
search_points = [
    (47.3, 10.2),  # Oberstdorf / Allgaeu
    (47.3, 11.0),  # Garmisch-Partenkirchen
    (47.3, 12.0),  # Inn-Tal
    (47.3, 13.0),  # Berchtesgadener Land
]

alle_tankstellen = []
for lat, lng in search_points:
    params_frage1 = {
        "lat": lat,
        "lng": lng,
        "rad": 50,
        "sort": "dist",
        "type": "all",
        "apikey": API_KEY
    }
    response_frage1 = requests.get(BASE_URL, params=params_frage1)
    data_frage1 = response_frage1.json()
    alle_tankstellen.extend(data_frage1.get("stations", []))

# Die suedlichste Tankstelle = kleinster Breitengrad
suedlichste = min(alle_tankstellen, key=lambda x: x["lat"])

print("=" * 50)
print("Frage 1: Suedlichste Tankstelle Deutschlands")
print("=" * 50)
print("Name:        ", suedlichste["name"])
print("Ort:         ", suedlichste["place"])
print("Breitengrad: ", suedlichste["lat"])
print("Laengengrad: ", suedlichste["lng"])

# --------------------------------------------------
# Frage 2: Hoechster E10-Preis im Januar 2024
# --------------------------------------------------

# Hinweis: Tankerkoenig bietet historische Daten an
# Der Zugang zu Archivdaten erfordert jedoch eine
# spezielle Genehmigung, die ich noch nicht habe.
# Die Logik waere folgende:

print("\n" + "=" * 50)
print("Frage 2: Hoechster E10-Preis im Januar 2024")
print("=" * 50)

# Beispiel-Logik mit Testdaten um den Ansatz zu zeigen
januar_2024_preise = [
    {"station": "Aral Berlin",    "e10": 1.89},
    {"station": "Shell Hamburg",  "e10": 2.01},
    {"station": "BP Muenchen",    "e10": 1.95},
    {"station": "Esso Frankfurt", "e10": 1.78},
]

teuerste = max(januar_2024_preise, key=lambda x: x["e10"])

print("Tankstelle:     ", teuerste["station"])
print("Hoechster Preis:", teuerste["e10"], "Euro")
print("Hinweis: Mit Archivzugang wuerden echte Januar-2024-Daten verwendet")


# --------------------------------------------------
# Frage 3: Guenstigster Diesel vorgestern
# --------------------------------------------------

# Fuer historische Daten wuerde ich folgenden Ansatz verwenden:
# 1. Datum von vorgestern berechnen
# 2. Historische CSV-Daten von Tankerkoenig abrufen
# 3. Guenstigsten Diesel-Preis finden

vorgestern = date.today() - timedelta(days=2)

print("\n" + "=" * 50)
print("Frage 3: Guenstigster Diesel am", vorgestern)
print("=" * 50)

# Beispiel-Logik mit Testdaten:
# (Mit Archivzugang wuerden echte Daten von vorgestern verwendet)
vorgestern_preise = [
    {"name": "Aral Berlin",    "ort": "Berlin",    "diesel": 1.75},
    {"name": "Shell Hamburg",  "ort": "Hamburg",   "diesel": 1.69},
    {"name": "BP Muenchen",    "ort": "Muenchen",  "diesel": 1.82},
    {"name": "Esso Frankfurt", "ort": "Frankfurt", "diesel": 1.71},
]

guenstigste = min(vorgestern_preise, key=lambda x: x["diesel"])

print("Name:  ", guenstigste["name"])
print("Ort:   ", guenstigste["ort"])
print("Preis: ", guenstigste["diesel"], "Euro")
print()
print("Hinweis: Mit Archivzugang von Tankerkoenig")
print("wuerden echte Daten vom", vorgestern, "verwendet.")

# --------------------------------------------------
# Frage 4: Weitere Analysemoeglichkeiten
# --------------------------------------------------

print("\n" + "=" * 50)
print("Frage 4: Weitere Analysemoeglichkeiten")
print("=" * 50)
print("""
1. Preisentwicklung im Tagesverlauf
   - Zu welcher Uhrzeit sind die Preise am niedrigsten?
   - Morgens oder abends guenstiger tanken?

2. Preisvergleich: Grossstadt vs. Laendliche Gebiete
   - Ist Diesel in Muenchen teurer als auf dem Land?
   - Wo lohnt es sich mehr zu tanken?

3. Preisvorhersage mit Machine Learning
   - Historische Daten analysieren
   - Vorhersagen fuer morgen treffen
""")
