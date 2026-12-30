import json
from connect import db

with open("data/sample_data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# Cargar editores (sin duplicar si lo corres más de una vez)
db.editores.delete_many({})
res_ed = db.editores.insert_many(data["editores"])
print(f"Editores cargados: {len(res_ed.inserted_ids)}")

# Cargar libros de ejemplo (sin borrar tus otros libros ni duplicar ISBN)
for libro in data["libros"]:
    db.libros.update_one({"isbn": libro["isbn"]}, {"$set": libro}, upsert=True)
print(f"Libros de muestra sincronizados: {len(data['libros'])}")