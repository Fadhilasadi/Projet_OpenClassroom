import pandas as pd
import json

# Chemins des fichiers
json_file_path = "/Users/fadhilasadi/Downloads/training_material_type_core.json"
csv_file_path = "/Users/fadhilasadi/Documents/Developer/learning/training_material_type_core.csv"

# Lire le fichier JSON
with open(json_file_path, "r", encoding="utf-8") as file:
    data = json.load(file)

# Vérifier si le JSON est une liste d'objets
if isinstance(data, list):
    df = pd.DataFrame(data)  
    df.to_csv(csv_file_path, index=False, encoding="utf-8", sep=",")  
    print(f"✅ Fichier CSV créé avec succès : {csv_file_path}")
else:
    print("⚠️ Le format JSON ne correspond pas à une liste d'objets, conversion non supportée.")

