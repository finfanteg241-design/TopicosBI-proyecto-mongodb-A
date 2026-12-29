# notebook/reads.py
from connect import db
from bson.objectid import ObjectId

libros = db.libros

# Encontrar todos
print("=== TODOS LOS LIBROS ===")
for doc in libros.find():
    print(doc)

# Filtrar por autor
print("\n=== LIBROS DE GABRIEL GARCÍA MÁRQUEZ ===")
for doc in libros.find({'autor': 'Gabriel García Márquez'}):
    print(doc['titulo'], doc['anio'])

# Operadores de comparación
# Mayor o igual a 1950
print("\n=== LIBROS DE 1950 EN ADELANTE ===")
for doc in libros.find({'anio': {'$gte': 1950}}):
    print(doc['titulo'], doc['anio'])

# Buscar por ObjectId
_example_id = ObjectId('000000000000000000000000')  # reemplaza
# libros.find_one({'_id': _example_id})