
# notebook/advanced_queries.py

# --- 9. Consultas avanzadas: operadores logicos (and, or, not, nor)
from connect import db
libros = db.libros

# $and implícito
print("=== $and implícito (Cervantes y año <= 1615) ===")
for doc in libros.find({'autor': 'Cervantes', 'anio': {'$lte': 1615}}):
    print(doc)

# $or
print("\n=== $or (Cervantes o año >= 1900) ===")
for doc in libros.find({'$or': [{'autor': 'Cervantes'}, {'anio': {'$gte': 1900}}]}):
    print(doc)

# $not
print("\n=== $not (año NO >= 2000) ===")
for doc in libros.find({'anio': {'$not': {'$gte': 2000}}}):
    print(doc)

# $nor
print("\n=== $nor (ni año < 1500 ni stock == 0) ===")
for doc in libros.find({'$nor': [{'anio': {'$lt': 1500}}, {'stock': 0}]}):
    print(doc)

# --- 10. Consultas en arrays y documentos embebidos ---

# $all - contiene todas las categorías dadas
print("\n=== $all (categorias: novela e historia) ===")
for doc in libros.find({'categorias': {'$all': ['novela', 'historia']}}):
    print(doc['titulo'], doc.get('categorias'))

# $size - arrays con longitud exacta
print("\n=== $size (categorias con exactamente 2 elementos) ===")
for doc in libros.find({'categorias': {'$size': 2}}):
    print(doc['titulo'], doc.get('categorias'))

# $elemMatch - filtro complejo en elementos del array
print("\n=== $elemMatch (reseñas de juan con puntos >= 4) ===")
for doc in libros.find({'reseñas': {'$elemMatch': {'usuario': 'juan', 'puntos': {'$gte': 4}}}}):
    print(doc['titulo'])

# Documentos embebidos
print("\n=== Documento embebido (editor.nombre: Santillana) ===")
for doc in libros.find({'editor.nombre': 'Santillana'}):
    print(doc['titulo'])

# Expresiones regulares (búsqueda por título que empiece con La)
print("\n=== $regex (títulos que empiezan con 'La') ===")
for doc in libros.find({'titulo': {'$regex': '^La', '$options': 'i'}}):
    print(doc['titulo'])


# --- 11. Ordenamiento, límites, saltos y contar ---

# Ordenar por año descendente, saltar 2, limitar 5
print("\n=== Ordenados por año desc (skip 2, limit 5) ===")
for doc in libros.find().sort('anio', -1).skip(2).limit(5):
    print(doc['titulo'], doc['anio'])

# Contar documentos
count = libros.count_documents({'anio': {'$gte': 1900}})
print('\nCantidad de libros desde 1900:', count)
