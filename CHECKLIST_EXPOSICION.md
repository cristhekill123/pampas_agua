# ✅ CHECKLIST - DÍA DE LA EXPOSICIÓN

## **ANTES DEL DÍA** (1-2 días antes)

- [ ] Leer RESUMEN_EXPOSICION.md (2-3 min)
- [ ] Leer GUIA_EXPOSICION.md completa (10-15 min)
- [ ] Ver MAPA_MENTAL_EXPOSICION.md (5 min)
- [ ] Ensayar la presentación oral (5-7 min)
- [ ] Probar la app localmente:
  - [ ] Activar .venv
  - [ ] Ejecutar `python app.py`
  - [ ] Abrir http://127.0.0.1:5000
  - [ ] Probar 2-3 predicciones
- [ ] Tomar pantallazos/videos de ejemplo (opcional)
- [ ] Preparar laptop con batería cargada
- [ ] Descargar/guardar todos los archivos

---

## **DURANTE LA EXPOSICIÓN**

### ✅ Antes de comenzar (5 min antes)
- [ ] Laptop conectada (HDMI/proyector)
- [ ] Internet verificada (para GitHub si es necesario)
- [ ] Servidor Flask corriendo (`python app.py`)
- [ ] Browser abierto en http://127.0.0.1:5000
- [ ] Archivos PDF listos en escritorio

### ✅ Introducción (0.5 min)
- [ ] Saludo y presentación
- [ ] Enunciar el problema: ❓ "¿Cuándo habrá agua?"
- [ ] Presentar solución: ✅ "Pampas Agua IA"

### ✅ Sección 1: ¿QUÉ ES? (1 min)
- [ ] Explicar: Sistema que predice disponibilidad
- [ ] Mostrar: 4 estados (CRÍTICA, BAJA, NORMAL, ABUNDANTE)
- [ ] Mencionar: Basado en 6 variables

### ✅ Sección 2: ¿CÓMO FUNCIONA? (2 min)
- [ ] Explicar los 5 pasos:
  - [ ] 1. Entrada (6 datos)
  - [ ] 2. Normalización
  - [ ] 3. Modelo IA (Perceptrón)
  - [ ] 4. Resultado (Probabilidad)
  - [ ] 5. Visualización
- [ ] Mostrar fórmula: z = Σ(w·x) + b
- [ ] Explicar Sigmoid: f(z) = 1/(1+e^-z)

### ✅ Sección 3: DEMO EN VIVO (2 min)
- [ ] Abrir navegador (http://127.0.0.1:5000)
- [ ] Rellenar formulario con valores de ejemplo:
  - [ ] Lluvia: 25
  - [ ] Temperatura: 18
  - [ ] Reservorio: 65
  - [ ] Días: 3
  - [ ] Consumo: 1 (Medio)
  - [ ] Humedad: 55
- [ ] Click en PREDECIR
- [ ] Explicar resultado:
  - [ ] Estado mostrado
  - [ ] Probabilidad %
  - [ ] Tendencia
  - [ ] Animación del caño
  - [ ] Nivel de piscina
  - [ ] Tabla de contribuciones
  - [ ] Proyección 4 días
  - [ ] Histórico

### ✅ Sección 4: TECNOLOGÍA (1 min)
- [ ] Mencionar stack:
  - [ ] Backend: Python + Flask
  - [ ] IA: Perceptrón
  - [ ] BD: SQLite + Supabase
  - [ ] Servidor: Render
  - [ ] Frontend: HTML + CSS
- [ ] Mostrar GitHub: https://github.com/cristhekill123/pampas_agua

### ✅ Sección 5: VENTAJAS (1 min)
- [ ] Explicable
- [ ] Rápido
- [ ] Preciso
- [ ] Interactivo
- [ ] Escalable
- [ ] Desplegable

### ✅ Sección 6: FUTURO (0.5 min)
- [ ] Fase 2: Sensores IoT
- [ ] Fase 3: Dashboard histórico
- [ ] Fase 4: IA más avanzada
- [ ] Fase 5: App móvil

### ✅ Cierre (0.5 min)
- [ ] Resumen de puntos clave
- [ ] "Preguntas?"

---

## **MATERIALES PARA LLEVAR**

- [ ] Laptop con código
- [ ] Cable HDMI (para proyector)
- [ ] Papel con apuntes/notas
- [ ] Tablet/teléfono como respaldo
- [ ] Pen drive con archivos (por si acaso)
- [ ] Estos 4 archivos impresos (opcional):
  - [ ] RESUMEN_EXPOSICION.md
  - [ ] MAPA_MENTAL_EXPOSICION.md
  - [ ] GUIA_EXPOSICION.md
  - [ ] Este CHECKLIST

---

## **ERRORES A EVITAR**

❌ No ensayar antes (nerviosismo)
❌ Asumir que funcionará "así nomás" (test primero)
❌ Ir muy rápido (hablar lentamente)
❌ No tener respuesta para preguntas (prepárate)
❌ Olvidar los detalles técnicos (lee la guía)
❌ No demostrar la app en vivo (eso es lo mejor)
❌ Llevar laptop sin batería (asegúrate)
❌ No tener internet para GitHub (lleva screenshots)

---

## **TIEMPO TOTAL ESTIMADO**

```
Introducción:        0.5 min ⏱
¿Qué es?:           1 min   ⏱
¿Cómo funciona?:    2 min   ⏱
Demo en vivo:       2 min   ⏱
Tecnología:         1 min   ⏱
Ventajas:           1 min   ⏱
Futuro:             0.5 min ⏱
Cierre:             0.5 min ⏱
─────────────────────────────
TOTAL:              8.5 min ⏱

(Deja 1-2 min para preguntas)
```

---

## **POSIBLES PREGUNTAS & RESPUESTAS RÁPIDAS**

| Pregunta | Respuesta Rápida |
|----------|------------------|
| ¿Qué es un Perceptrón? | Red neuronal simple con 1 neurona que aprende patrones |
| ¿Cómo se entrena? | Backpropagation ajusta pesos iterativamente (ya hecho) |
| ¿Se puede mejorar? | Sí, con más datos y algoritmos más complejos |
| ¿Cuánta precisión? | Depende del set de entrenamiento (80-95% típico) |
| ¿Funciona sin internet? | Sí en local; para Supabase necesita conexión |
| ¿Cuesta dinero? | No, código abierto. Supabase tiene tier gratuito |
| ¿Se puede usar en otros lugares? | Sí, solo repite el modelo con datos locales |

---

## **FRASES CLAVE PARA USAR**

✨ "La IA predice analizando 6 variables"
✨ "El Perceptrón es como un cerebro simple"
✨ "La Sigmoid convierte números en probabilidades"
✨ "La visualización lo hace comprensible"
✨ "Es escalable a múltiples ubicaciones"
✨ "GitHub permite colaboración y transparencia"

---

## **SI ALGO FALLA**

### App no abre
- [ ] Verifica que Flask esté corriendo
- [ ] Intenta: `python app.py`
- [ ] Abre: http://127.0.0.1:5000 en navegador

### No hay internet
- [ ] GitHub link es opcional (tienes código local)
- [ ] Lleva pantallazos de repo como respaldo

### Laptop se cuelga
- [ ] Reinicia Flask
- [ ] Abre nueva ventana del navegador
- [ ] Si no funciona: muestra pantallazos pre-grabados

### Olvidas algo durante la exposición
- [ ] Ten RESUMEN_EXPOSICION.md a mano
- [ ] Consulta MAPA_MENTAL_EXPOSICION.md si pierdes hilo

---

## **DESPUÉS DE LA EXPOSICIÓN**

- [ ] Recolectar feedback
- [ ] Tomar nota de preguntas frecuentes
- [ ] Grabar video de la presentación (si es posible)
- [ ] Compartir GitHub con la audiencia
- [ ] Actualizar código con sugerencias

---

## **CONTACTO/REFERENCIAS**

```
📧 Email: [tu email]
🐙 GitHub: https://github.com/cristhekill123/pampas_agua
💻 Tech Stack: Python 3.11, Flask, ML, Supabase, Render
🏫 Para: Escuela Profesional de Sistemas
```

---

**¡BUENA SUERTE EN LA EXPOSICIÓN! 🎉**

**Recuerda:**
- Respira profundo
- Habla lentamente
- Haz eye contact
- Muestra entusiasmo
- Disfruta presentar tu proyecto

**¡Tú puedes! 💪**
