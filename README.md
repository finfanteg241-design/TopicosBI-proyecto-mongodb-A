# 📚 TopicosBI - Proyecto MongoDB

Proyecto práctico de **Tópicos de Business Intelligence** enfocado en la conexión, operaciones CRUD, consultas avanzadas, optimización con índices, pipelines de agregación e integración continua (CI) con **MongoDB**, **Python** y **PyMongo**.

---

## 📁 Estructura del proyecto

```text
TopicosBI-proyecto-mongodb/
├── .env
├── .gitignore
├── requirements.txt
├── README.md
├── notebook/
│   ├── connect.py
│   ├── inserts.py
│   ├── reads.py
│   ├── updates.py
│   ├── deletes.py
│   ├── advanced_queries.py
│   ├── aggregation_examples.py
│   └── indexes_and_perf.py
└── Jenkinsfile
```

> **Nota:** Se utiliza `notebook/` para los scripts ejecutables en Python y `notebooks/` para exploración interactiva.

---

## 🛠️ Requisitos previos

* **Python 3.10+**
* **MongoDB** ejecutándose en local (`mongodb://localhost:27017`)
* **Git** (opcional, para control de versiones)

---

## 🚀 Pasos rápidos de instalación

1. **Clonar el repositorio y entrar a la carpeta:**
   ```bash
   git clone <URL_DE_TU_REPOSITORIO>
   cd TopicosBI-proyecto-mongodb
   ```

2. **Crear el entorno virtual:**
   ```bash
   python -m venv myenv
   ```

3. **Activar el entorno virtual:**
   * **Windows (Git Bash):**
     ```bash
     source myenv/Scripts/activate
     ```
   * **Windows (PowerShell):**
     ```powershell
     myenv\Scripts\Activate.ps1
     ```
   * **Linux / macOS:**
     ```bash
     source myenv/bin/activate
     ```

4. **Instalar las dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Configurar las variables de entorno:**
   Crea un archivo `.env` en la raíz del proyecto con la conexión a tu base de datos local:
   ```env
   MONGODB_URI=mongodb://localhost:27017
   MONGODB_NAME=biblioteca27
   ```
   *(El archivo `.env` y la carpeta `myenv/` están protegidos en el `.gitignore` para no subirse al repositorio).*

---

## ▶️ Orden de ejecución de los scripts

Con el entorno virtual `(myenv)` activado, ejecuta los scripts en el siguiente orden:

| Paso | Script | Descripción |
| :--- | :--- | :--- |
| **1** | `python notebook/connect.py` | Valida la conexión a MongoDB y lista las colecciones. |
| **2** | `python notebook/inserts.py` | Inserta documentos (`insert_one` e `insert_many`) en `libros`. |
| **3** | `python notebook/reads.py` | Consultas básicas y filtros por autor y año. |
| **4** | `python notebook/updates.py` | Actualizaciones con `update_one`, `update_many`, `replace_one` y `bulk_write`. |
| **5** | `python notebook/deletes.py` | Eliminación controlada de documentos (`delete_one` y `delete_many`). |
| **6** | `python notebook/advanced_queries.py` | Operadores lógicos (`$and`, `$or`, `$not`, `$nor`), arrays, embebidos, regex, ordenamiento y conteo. |
| **7** | `python notebook/indexes_and_perf.py` | Creación y gestión de índices simples, compuestos, multikey y únicos. |
| **8** | `python notebook/aggregation_examples.py` | Pipelines de agregación (`$group`, `$sort`, `$unwind`, `$lookup`, `$project`). |

---

## ⚙️ Integración Continua (Jenkins)

El repositorio incluye un **`Jenkinsfile`** declarativo con las etapas de:
* **Checkout:** Descarga el código fuente del repositorio.
* **Install:** Crea el entorno virtual `myenv` e instala las dependencias de `requirements.txt`.
* **Run tests:** Ejecuta la validación del entorno mediante `pytest`.