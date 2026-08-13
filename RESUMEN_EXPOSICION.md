# ⚡ RESUMEN RÁPIDO - PAMPAS AGUA IA
## Para Presentación de 1-2 minutos

---

## **EL PROBLEMA**
❓ ¿Cuándo habrá agua en el reservorio de la Residencia?

---

## **LA SOLUCIÓN**
✅ **Pampas Agua IA**: Modelo que predice disponibilidad de agua

---

## **¿CÓMO FUNCIONA?**

```
Lluvia (mm)
Temperatura (°C)      ┐
Nivel Reservorio (%)  ├──→ MODELO IA ──→ PREDICCIÓN
Días sin lluvia       │   (Perceptrón)
Consumo               │
Humedad Suelo         ┘
```

### Resultado:
```
✅ Estado: NORMAL
📊 Probabilidad: 67%
📈 Tendencia: ESTABLE
🚰 Caño azul (chorro normal)
💧 Piscina llena al 67%
```

---

## **TECNOLOGÍA**

| Qué | Con Qué |
|-----|---------|
| Backend | Python + Flask |
| IA | Perceptrón (red neuronal simple) |
| Datos | SQLite (local) + Supabase (nube) |
| Servidor | Render (público) |
| Interfaz | HTML + CSS + Animaciones |

---

## **¿CÓMO SE USA?**

### Localmente:
```bash
python app.py
# Abre: http://127.0.0.1:5000
```

### En producción:
```bash
# GitHub → Render → Supabase
# URL pública lista
```

---

## **¿CÓMO APRENDE?**

```
1. Entrada: 6 variables normalizadas [0-1]
   ↓
2. Fórmula: z = w₁×x₁ + w₂×x₂ + ... + b
   ↓
3. Función Sigmoid: f(z) = 1/(1+e^-z)
   ↓
4. Salida: Probabilidad [0-100%]
   ↓
5. Clasificación: CRÍTICA | BAJA | NORMAL | ABUNDANTE
```

**Pesos optimizados (ya entrenados):**
```
Lluvia: +1.2 (muy importante ↑)
Temperatura: -0.5 (inversa ↓)
Reservorio: +1.3 (muy importante ↑)
Días sin lluvia: -0.8 (inversa ↓)
Consumo: -1.5 (inversa ↓)
Humedad: +0.6 (importante ↑)
```

---

## **VENTAJAS**

✅ Explicable (ves por qué predice)
✅ Rápido (< 100ms)
✅ Preciso (basado en datos reales)
✅ Interactivo (visualización dinámica)
✅ Escalable (múltiples ubicaciones)
✅ Desplegable (local + nube)

---

## **DEMO EN VIVO**

Si tienes 2 minutos:
1. Abre http://127.0.0.1:5000
2. Rellena el formulario
3. Click en "PREDECIR"
4. Explica: caño + piscina + tabla

---

## **PUNTOS CLAVE**

🎯 **Problema**: Predicción de disponibilidad de agua
🎯 **Solución**: IA + visualización interactiva
🎯 **Impacto**: Planificación anticipada
🎯 **Tecnología**: Stack moderno
🎯 **Futuro**: Sensores IoT + IA avanzada

---

## **MEME TÉCNICO**

```
El modelo recibe 6 datos
      ↓
Los multiplica por pesos
      ↓
Los suma
      ↓
Aplica una función mágica (sigmoid)
      ↓
¡Boom! 💧 Predicción lista
```

---

**¡Listo para presentar! 🎉**
