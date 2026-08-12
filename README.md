# Pampas Agua IA — Prototipo local

Proyecto mínimo en Python/Flask para predecir disponibilidad de agua y explicar la predicción.

Requisitos
- Python 3.8+
- Crear y activar un entorno virtual

Instalación rápida

```bash
cd "c:/xampp/htdocs/stock en botica/python_pampas_agua"
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python init_db.py
python app.py
```

Abrir en el navegador: http://localhost:5000

Descripción
- `model.py`: modelo explicable (perceptrón) con normalización, contribuciones, tendencia y proyección simple.
- `app.py`: servidor Flask con formulario y guardado en SQLite.
- `db.py`: utilidades SQLite para guardar predicciones en `pampas_agua.db`.

Siguientes pasos sugeridos
- Mejorar la normalización con datos reales.
- Añadir endpoints para zonas y carga por CSV/BD.
- Añadir tests unitarios y CI.
