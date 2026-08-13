# Residencia — Predicción del Nivel del Reservorio

Sistema de predicción de disponibilidad de agua en el reservorio de la Residencia de la Escuela Profesional de Sistemas, desarrollado con Python/Flask.

## Características

- **Predicción basada en IA**: Modelo de perceptrón simple con análisis explicable
- **Visualización interactiva**: Animación de piscina/caño según nivel predicho
- **Almacenamiento flexible**: SQLite (desarrollo) o Postgres/Supabase (producción)
- **Proyección a 4 días**: Tendencia y predicción futura
- **Análisis de contribuciones**: Qué variables afectan más la predicción

## Requisitos

- Python 3.8+
- pip (gestor de paquetes)
- (Opcional) Cuenta en Supabase y Render para despliegue

## Instalación Local

### Paso 1: Clonar/descargar el proyecto
```bash
cd C:\xampp\htdocs\python_pampas_agua
```

### Paso 2: Crear y activar entorno virtual
```powershell
# Windows PowerShell
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
```

### Paso 3: Instalar dependencias
```bash
pip install -r requirements.txt
```

### Paso 4: Crear base de datos local
```bash
python init_db.py
```

### Paso 5: Iniciar servidor
```bash
python app.py
```

Abre en el navegador: **http://127.0.0.1:5000**

## Migración a Supabase (Postgres)

### 1. Crear proyecto en Supabase
- Crea una cuenta en https://app.supabase.com
- New project → rellena nombre y contraseña → Create project
- Espera a que la BD esté lista (3-5 min)

### 2. Crear tabla en Supabase
- Abre el proyecto → SQL Editor → New query
- Pega el contenido de `supabase_schema.sql` y ejecuta (Run)
  ```sql
  CREATE TABLE IF NOT EXISTS public.predictions (
    id serial PRIMARY KEY,
    ts timestamptz DEFAULT now(),
    inputs jsonb,
    label varchar(255),
    probability double precision,
    trend varchar(255)
  );
  CREATE INDEX IF NOT EXISTS idx_predictions_ts ON public.predictions (ts DESC);
  ```

### 3. Obtener DATABASE_URL
- En Supabase: Settings → Database → Connection string
- Copia la URI de conexión (reemplaza `[YOUR-PASSWORD]` con tu contraseña)

### 4. Migrar datos (opcional)
Si tienes predicciones en SQLite y quieres transferirlas a Supabase:

```powershell
.\.venv\Scripts\Activate.ps1
$env:DATABASE_URL = "postgresql://postgres:[PASSWORD]@[HOST]:[PORT]/postgres"
python scripts/migrate_sqlite_to_supabase.py
```

## Despliegue en Render

### 1. GitHub (ya hecho)
El código está en: https://github.com/cristhekill123/pampas_agua

### 2. Render
- Crea cuenta en https://render.com
- New → Web Service
- Connect GitHub → selecciona `cristhekill123/pampas_agua`
- Configuración:
  - **Name**: pampas-agua (o tu nombre)
  - **Build command**: `pip install -r requirements.txt`
  - **Start command**: `gunicorn -w 4 "app:app"`
  - **Environment**:
    - `DATABASE_URL`: tu connection string de Supabase
    - `FLASK_ENV`: `production`
- Deploy y abre la URL pública

## Estructura del Proyecto

```
pampas_agua/
├── app.py                           # Servidor Flask
├── model.py                         # Modelo de predicción (perceptrón)
├── db.py                            # Funciones de base de datos
├── init_db.py                       # Inicializador de SQLite
├── requirements.txt                 # Dependencias Python
├── supabase_schema.sql              # SQL para Supabase
├── .gitignore                       # Archivos ignorados por Git
├── README.md                        # Este archivo
├── scripts/
│   └── migrate_sqlite_to_supabase.py  # Script de migración
├── static/
│   ├── css/style.css                # Estilos y animaciones
│   └── js/ui.js                     # Interactividad
└── templates/
    └── index.html                   # Plantilla HTML
```

## Variables de Entrada

| Variable | Rango | Unidad | Descripción |
|----------|-------|--------|-------------|
| Lluvia | 0-100+ | mm | Precipitación medida (pluviómetro o estimación) |
| Temperatura | -10-40 | °C | Temperatura ambiental |
| Nivel reservorio | 0-100 | % | Porcentaje actual del reservorio |
| Días sin lluvia | 0-30+ | días | Días desde la última precipitación |
| Consumo | 0-2 | nivel | Bajo (0), Medio (1), Alto (2) |
| Humedad suelo | 0-100 | % | Porcentaje de humedad del suelo |

## Salida (Predicción)

- **Label**: CRÍTICA | BAJA | NORMAL | ABUNDANTE
- **Probabilidad**: 0-100%
- **Tendencia**: DISMINUYENDO | ESTABLE | AUMENTANDO
- **Contribuciones**: Impacto de cada variable en la predicción

## Desarrollo

### Archivos principales

- **model.py**: Modelo explicable con perceptrón, normalización, análisis de contribuciones, tendencia y proyección
- **app.py**: Servidor Flask, manejo de rutas, almacenamiento de predicciones
- **db.py**: Interfaz con SQLite (se puede adaptar para Postgres)
- **templates/index.html**: UI interactiva con animaciones CSS y Jinja2

### Próximas mejoras

- [ ] Integrar sensores en tiempo real
- [ ] API REST para consultas programáticas
- [ ] Dashboard con gráficos de histórico
- [ ] Tests unitarios y CI/CD avanzado
- [ ] Autenticación de usuarios
- [ ] Modelo de ML más sofisticado (LSTM, Random Forest)

## Notas de Seguridad

- La base de datos SQLite (`pampas_agua.db`) está en `.gitignore` (no se sube a GitHub)
- Para producción, usa Supabase (Postgres) en lugar de SQLite
- No compartas tu `DATABASE_URL` públicamente (es como una contraseña)
- Habilita Row Level Security (RLS) en Supabase para proteger datos

---

Desarrollado para la Escuela Profesional de Sistemas.  
GitHub: https://github.com/cristhekill123/pampas_agua
