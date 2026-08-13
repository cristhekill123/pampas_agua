import sqlite3
import json
from pathlib import Path

# Ruta de la base de datos SQLite local
RUTA_BD = Path(__file__).parent / 'pampas_agua.db'

def inicializar_bd():
    """Crea la tabla de predicciones si no existe"""
    conexion = sqlite3.connect(RUTA_BD)
    cursor = conexion.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS predicciones (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ts DATETIME DEFAULT CURRENT_TIMESTAMP,
        entradas TEXT,
        etiqueta TEXT,
        probabilidad REAL,
        tendencia TEXT
    )
    ''')
    conexion.commit()
    conexion.close()

def guardar_prediccion(entradas: dict, etiqueta: str, probabilidad: float, tendencia: str):
    """Guarda una predicción en la base de datos"""
    conexion = sqlite3.connect(RUTA_BD)
    cursor = conexion.cursor()
    cursor.execute(
        'INSERT INTO predicciones (entradas, etiqueta, probabilidad, tendencia) VALUES (?, ?, ?, ?)',
        (json.dumps(entradas), etiqueta, float(probabilidad), tendencia)
    )
    conexion.commit()
    conexion.close()

def obtener_recientes(limite=50):
    """Obtiene las predicciones más recientes"""
    conexion = sqlite3.connect(RUTA_BD)
    cursor = conexion.cursor()
    cursor.execute(
        'SELECT id, ts, entradas, etiqueta, probabilidad, tendencia FROM predicciones ORDER BY ts DESC LIMIT ?', 
        (limite,)
    )
    filas = cursor.fetchall()
    conexion.close()
    
    resultados = []
    for fila in filas:
        resultados.append({
            'id': fila[0], 
            'ts': fila[1], 
            'entradas': json.loads(fila[2]), 
            'etiqueta': fila[3], 
            'probabilidad': fila[4], 
            'tendencia': fila[5]
        })
    return resultados
