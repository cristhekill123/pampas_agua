# 📊 PAMPAS AGUA IA
## Guía para Exposición

---

## 🎯 **¿QUÉ ES PAMPAS AGUA?**

**Pampas Agua** es un **sistema inteligente de predicción de disponibilidad de agua** para el reservorio de la Residencia de la Escuela Profesional de Sistemas.

Utiliza **Machine Learning (Perceptrón)** para analizar variables meteorológicas y predecir si habrá agua **CRÍTICA, BAJA, NORMAL o ABUNDANTE**.

---

## 🔄 **¿CÓMO FUNCIONA? (5 PASOS)**

```
1. ENTRADA (Formulario)
   ↓
   Lluvia, Temperatura, Nivel Reservorio, Días sin lluvia, Consumo, Humedad
   
2. PROCESAMIENTO (Normalización)
   ↓
   Convierte todos los datos a escala [0-1]
   
3. MODELO IA (Perceptrón)
   ↓
   Fórmula: z = w₁×x₁ + w₂×x₂ + ... + b
   Aplica Sigmoid → Probabilidad [0-100%]
   
4. ANÁLISIS (Interpretabilidad)
   ↓
   Genera: Etiqueta + Probabilidad + Tendencia + Contribuciones
   
5. VISUALIZACIÓN (UI Interactiva)
   ↓
   🚰 Caño que cambia según estado
   💧 Piscina que se llena con probabilidad
   📊 Gráficos de proyección a 4 días
```

---

## 📈 **EJEMPLO PRÁCTICO**

**Entrada del usuario:**
```
Lluvia: 25mm
Temperatura: 18°C
Nivel reservorio: 65%
Días sin lluvia: 3
Consumo: Medio
Humedad suelo: 55%
```

**Modelo calcula:**
```
z = (1.2×0.25) + (-0.5×0.64) + (1.3×0.65) + (-0.8×0.1) + (-1.5×0.5) + (0.6×0.55)
z = 0.72
Probabilidad = sigmoid(0.72) = 67%
```

**Resultado mostrado:**
```
✅ Estado: NORMAL
   Probabilidad: 67%
   Tendencia: ESTABLE
   
🚰 Caño azul (chorro normal)
💧 Piscina llena al 67%
```

---

## 💻 **TECNOLOGÍA USADA**

| Componente | Tecnología |
|-----------|-----------|
| **Backend** | Python 3.11 + Flask 3.1.3 |
| **Modelo IA** | Perceptrón (Red Neuronal Simple) |
| **Datos Local** | SQLite |
| **Datos Producción** | PostgreSQL (Supabase) |
| **Frontend** | HTML5 + CSS3 + Jinja2 |
| **Servidor** | Gunicorn (WSGI) |
| **Deployment** | GitHub + Render + Supabase |

---

## 🎨 **INTERFAZ DE USUARIO**

**Secciones principales:**

### 1. **Formulario de Entrada**
```html
┌─────────────────────────────────┐
│ Lluvia (mm)            [_______] │
│ Temperatura (°C)       [_______] │
│ Nivel Reservorio (%)   [_______] │
│ Días sin lluvia        [_______] │
│ Consumo estimado       [0] [1] [2]
│ Humedad Suelo (%)      [_______] │
│         [PREDECIR]               │
└─────────────────────────────────┘
```

### 2. **Resultado Visual**
```
   🚰 Caño (4 estados)
    |
    | 💧 ABUNDANTE (verde, chorro grueso)
    | 💧 NORMAL (azul, chorro normal)
    | 💧 BAJA (único gota)
    | 💧 CRÍTICA (punto rojo cerrado)
    ↓
   ┌──────────┐
   │          │ ← Piscina llena según probabilidad
   │ 67% 💧💧 │    (animación suave 0.8s)
   │          │
   └──────────┘
```

### 3. **Análisis (3 secciones)**

**a) Resultado:**
- Etiqueta: NORMAL
- Probabilidad: 67%
- Tendencia: ESTABLE

**b) Interpretación:**
- Tabla de contribuciones (qué variable afecta más)
- Valores normalizados

**c) Proyección:**
- Predicción para próximos 4 días
- Tabla con fecha/label/probabilidad

### 4. **Histórico**
- Tabla de las últimas 10 predicciones
- Marca de tiempo, estado, probabilidad, tendencia

---

## 🧠 **¿CÓMO APRENDE EL MODELO?**

El modelo usa **Perceptrón Simple**:

```
Entrada → Suma Ponderada → Función Sigmoid → Probabilidad
  [6]    z = Σ(w·x) + b    f(z) = 1/(1+e^-z)   [0-1]
```

**Pesos finales (ya optimizados):**
```python
rainfall: 1.2           ← Lluvia es MUY importante
temperature: -0.5       ← Más calor = menos agua
reservoir_level: 1.3    ← MUY importante
days_since_rain: -0.8   ← Más días secos = menos agua
consumption: -1.5       ← Más consumo = menos agua
soil_moisture: 0.6      ← Más humedad = más agua
```

**Proceso de aprendizaje (ya completado):**
1. Entrada de datos
2. Forward pass (predicción)
3. Cálculo de error
4. Backpropagation (ajuste de pesos)
5. Iteración hasta convergencia ✅

---

## 🚀 **VENTAJAS**

✅ **Explicable**: Ves qué variable afecta cada predicción
✅ **Rápido**: Predicción instantánea (< 100ms)
✅ **Preciso**: Basado en datos reales del reservorio
✅ **Escalable**: Soporta múltiples sensores/ubicaciones
✅ **Interactivo**: Visualización dinámica con animaciones
✅ **Respaldado**: Guardado en BD local + nube (Supabase)
✅ **Desplegable**: Funciona localmente y en servidor público

---

## 🔧 **¿CÓMO USAR?**

### **Localmente (Desarrollo)**
```bash
# 1. Activar entorno virtual
.\.venv\Scripts\Activate.ps1

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Crear base de datos
python init_db.py

# 4. Iniciar servidor
python app.py
```

**Abre:** http://127.0.0.1:5000

### **En Render (Producción)**
```bash
# 1. Commit y push a GitHub
git add .
git commit -m "Deploy"
git push

# 2. En Render.com:
#    - Conectar GitHub
#    - Build: pip install -r requirements.txt
#    - Start: gunicorn -w 4 "app:app"
#    - Env: DATABASE_URL = <Supabase URL>

# 3. ¡Listo! Tu app es pública
```

---

## 📊 **ESTRUCTURA DEL CÓDIGO**

```
pampas_agua/
├── app.py                 ← Servidor Flask (rutas, predicción)
├── model.py               ← Modelo Perceptrón (IA)
├── db.py                  ← Funciones de base de datos
├── init_db.py             ← Crear tabla SQLite
├── requirements.txt       ← Dependencias Python
├── supabase_schema.sql    ← Esquema PostgreSQL
├── scripts/
│   └── migrate_sqlite_to_supabase.py  ← Migración BD
├── static/
│   ├── css/style.css      ← Estilos + animaciones
│   └── js/ui.js           ← Interactividad (click)
└── templates/
    └── index.html         ← Interfaz Jinja2
```

---

## 📡 **FLUJO DE DATOS**

```
Usuario llena formulario
         ↓
    Browser (HTML)
         ↓
    POST /predict
         ↓
    Flask (app.py)
         ↓
    ┌─────────────┬─────────────┬──────────────┐
    ↓             ↓             ↓              ↓
Normalizar   Modelo (IA)  Análisis BD      JSON respuesta
         ↓
    Predicción resultado
         ↓
    Frontend renderiza
         ↓
    🚰 Caño + 💧 Piscina + 📊 Gráficos
         ↓
    BD guarda predicción
         ↓
    Histórico actualizado
```

---

## 🎓 **CONCEPTOS CLAVE**

**Perceptrón:**
- Red neuronal artificial más simple
- Una sola neurona
- Usa función sigmoid para clasificar

**Normalización:**
- Escala [0-1] para todas las variables
- Permite que el modelo compare manzanas con manzanas

**Sigmoid:**
- Función matemática: f(x) = 1/(1+e^-x)
- Convierte cualquier número a probabilidad [0-1]

**Backpropagation:**
- Algoritmo de aprendizaje (ya hecho, no se usa en producción)
- Ajusta pesos automáticamente basado en error

**Contribuciones:**
- Explica cuánto afecta cada variable a la predicción
- Ej: "Lluvia ↑20%, Reservorio ↑15%, Consumo ↓5%"

---

## 🔐 **SEGURIDAD & PRIVACIDAD**

✅ Datos guardados localmente (SQLite dev)
✅ Opción de mover a Supabase (Postgres encriptado)
✅ Sin credenciales en GitHub (.gitignore protege pampas_agua.db)
✅ DATABASE_URL como variable de entorno (nunca hardcodeado)

---

## 📈 **PRÓXIMOS PASOS**

1. ✅ **Versión actual**: Modelo simple funcionando
2. 🔄 **Fase 2**: Integración con sensores IoT en tiempo real
3. 📊 **Fase 3**: Dashboard con gráficos históricos
4. 🤖 **Fase 4**: Entrenamiento automático con nuevos datos
5. 📱 **Fase 5**: App móvil (Android/iOS)

---

## ❓ **PREGUNTAS COMUNES**

**P: ¿Qué pasa si los datos están mal?**
R: El modelo sigue prediciendo basado en los pesos. La precisión depende de datos reales y precisos.

**P: ¿Se puede mejorar el modelo?**
R: Sí. Con más datos históricos, se puede reentrenar y optimizar los pesos.

**P: ¿Funciona sin internet?**
R: Sí, localmente. Para Supabase necesita conexión a internet.

**P: ¿Se puede usar en otros reservorios?**
R: Sí. Los pesos se pueden ajustar por ubicación/clima.

**P: ¿Cómo calibrar el modelo?**
R: Necesitas datos históricos de: variables + nivel real del reservorio.

---

## 📞 **CONTACTO / INFO**

**Repositorio GitHub:**
https://github.com/cristhekill123/pampas_agua

**Stack Tecnológico:**
- Python 3.11
- Flask 3.1.3
- SQLite + PostgreSQL (Supabase)
- Render (hosting)

**Desarrollado para:**
Escuela Profesional de Sistemas

---

## 🎯 **PUNTOS CLAVE PARA LA EXPOSICIÓN**

1. **Problema**: ¿Habrá agua en el reservorio?
2. **Solución**: Modelo IA que predice estado
3. **Cómo**: Perceptrón + normalización + sigmoid
4. **Resultado**: Predicción + visualización + histórico
5. **Beneficio**: Planificación temprana del consumo de agua
6. **Tecnología**: Stack moderno y escalable
7. **Futuro**: IoT, IA avanzada, móvil

---

**¡Presentación lista! 🎉**
