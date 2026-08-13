# 🗺️ MAPA MENTAL - PAMPAS AGUA IA
## Estructura de la Exposición

```
                    PAMPAS AGUA IA
                        (Centro)
                          |
            ┌─────────────┼─────────────┬──────────────┐
            |             |             |              |
        ¿QUÉ ES?     ¿CÓMO FUNCIONA?  TECH STACK   DEMO/USO
            |             |             |              |
            |             |             |              |
     ┌──────┴──────┐  ┌───┴────┐   ┌───┴────┐    ┌────┴─────┐
     |             |  |        |   |        |    |          |
  Problema    Solución  5 Pasos  IA    Frontend   Datos   Localidad
     |             |       |      |        |        |          |
  ❓ Agua?   ✅ Predice  1-5    Python  HTML+CSS  SQLite    Dev/Prod
             Label+Prob        +Flask   +Anima   +Postgres
             +Trend          Perceptrón  ciones

```

---

## **GUIÓN SUGERIDO** (5-7 minutos)

### **INTRODUCCIÓN** (1 min)
```
"Buenas, voy a mostrarles Pampas Agua, un sistema que 
predice la disponibilidad de agua en el reservorio usando IA."

Problema: ¿Cuándo habrá agua?
Solución: Modelo que predice el estado
```

### **¿CÓMO FUNCIONA?** (2 min)
```
"El sistema tiene 5 pasos:

1. ENTRADA: 6 datos (lluvia, temperatura, etc.)
   → Mostrar formulario en pantalla

2. NORMALIZACIÓN: Escala [0-1]
   → Explica: para que el modelo entienda todo igual

3. MODELO IA: Fórmula matemática (Perceptrón)
   → z = 1.2×lluvia - 0.5×temp + 1.3×reservorio + ...
   → Sigmoid: f(z) = 1/(1+e^-z)

4. RESULTADO: Probabilidad [0-100%]
   → Clasificación: CRÍTICA | BAJA | NORMAL | ABUNDANTE

5. VISUALIZACIÓN: UI interactiva
   → 🚰 Caño azul, 💧 Piscina, 📊 Gráficos
"
```

### **DEMO EN VIVO** (2 min)
```
"Ahora una demostración:

[Abre http://127.0.0.1:5000]

Supongamos que:
- Lluvia: 25mm
- Temperatura: 18°C
- Reservorio: 65%
- Días sin lluvia: 3
- Consumo: Medio
- Humedad: 55%

[Rellena el formulario]
[Click PREDECIR]

¡Resultado!
- Estado: NORMAL
- Probabilidad: 67%
- Tendencia: ESTABLE
- Caño azul con flujo normal
- Piscina al 67%

El sistema también muestra:
- Tabla de contribuciones (qué afecta más)
- Proyección a 4 días
- Histórico de predicciones
"
```

### **TECNOLOGÍA** (1 min)
```
"Por detrás, usamos:
- Python + Flask (servidor)
- Perceptrón (red neuronal simple)
- SQLite (datos locales) + Supabase (nube)
- Render (servidor público)
- CSS3 (animaciones)

Todo está en GitHub: 
https://github.com/cristhekill123/pampas_agua
"
```

### **VENTAJAS & FUTURO** (1 min)
```
"Ventajas:
✅ Explicable: ves por qué predice
✅ Rápido: predicción instantánea
✅ Escalable: múltiples ubicaciones
✅ Interactivo: visualización dinámica

Futuro:
🔄 Integración con sensores IoT
📊 Dashboard con histórico
🤖 IA más sofisticada (LSTM, Random Forest)
📱 App móvil
"
```

### **CONCLUSIÓN** (0.5 min)
```
"En resumen:
Pampas Agua es una solución práctica, moderna y escalable
para predecir disponibilidad de agua usando Machine Learning.

¿Preguntas?"
```

---

## **MATERIALES DE APOYO**

| Archivo | Para Qué |
|---------|----------|
| RESUMEN_EXPOSICION.md | Flash cards rápidas |
| GUIA_EXPOSICION.md | Guía completa y detallada |
| app.py | Código del servidor |
| model.py | Lógica del modelo IA |
| README.md | Documentación del proyecto |

---

## **SLIDES SUGERIDAS** (si usas PowerPoint)

### Slide 1: Título
```
🌊 PAMPAS AGUA IA
Predicción de Disponibilidad de Agua
Escuela Profesional de Sistemas
```

### Slide 2: El Problema
```
❓ ¿Cuándo habrá agua en el reservorio?
- Sin datos = sin plan
- Riesgo de desabastecimiento
- Necesidad de predicción
```

### Slide 3: La Solución
```
✅ Pampas Agua IA
- Predice estado del agua
- Basado en variables reales
- Interfaz visual e interactiva
```

### Slide 4: Cómo Funciona (Diagrama)
```
[Mostrar los 5 pasos en diagrama]
Entrada → Normalización → Modelo → Resultado → Visualización
```

### Slide 5: Ejemplo Real
```
Entrada:
- Lluvia: 25mm
- Temperatura: 18°C
- Reservorio: 65%
- Días: 3
- Consumo: Medio
- Humedad: 55%

↓

Salida:
✅ NORMAL (67%)
→ Caño azul, Piscina al 67%, Estable
```

### Slide 6: Tecnología
```
Backend: Python + Flask
IA: Perceptrón
Datos: SQLite + Supabase
Servidor: Render
GitHub: [enlace]
```

### Slide 7: Ventajas
```
✅ Explicable
✅ Rápido
✅ Preciso
✅ Interactivo
✅ Escalable
✅ Desplegable
```

### Slide 8: Futuro
```
🔄 Fase 2: Sensores IoT
📊 Fase 3: Dashboard histórico
🤖 Fase 4: IA avanzada
📱 Fase 5: App móvil
```

### Slide 9: Conclusión
```
Pampas Agua: IA + Visualización
→ Solución práctica y moderna
→ Planificación anticipada del agua
→ Escalable a más ubicaciones
```

### Slide 10: Contacto
```
GitHub: https://github.com/cristhekill123/pampas_agua
Tecnología: Python, Flask, ML
Contacto: [tu email]
```

---

## **TIPS PARA LA EXPOSICIÓN**

1. **Práctica**: Ensaya los 5-7 minutos antes
2. **Ritmo**: Habla lento y claro
3. **Entusiasmo**: Muestra pasión por el proyecto
4. **Demo**: Haz demo en vivo (genera confianza)
5. **Interacción**: Invita preguntas al final
6. **Resumen**: Cierra con los puntos clave
7. **Contacto**: Deja tu GitHub/email visible

---

## **POSIBLES PREGUNTAS**

**P: ¿Qué pasa si los datos son incorrectos?**
R: El modelo predice basado en los pesos, pero la precisión depende de datos reales y precisos. Es importante calibrar con datos históricos confiables.

**P: ¿Se puede mejorar el modelo?**
R: Sí, con más datos se puede reentrenar y optimizar los pesos. Incluso cambiar a modelos más complejos (LSTM, Random Forest).

**P: ¿Cuánta precisión tiene?**
R: Depende del conjunto de entrenamiento. Actualmente usa pesos iniciales; con datos reales se optimiza.

**P: ¿Funciona sin internet?**
R: Sí en local (SQLite). Para Supabase necesita conexión.

**P: ¿Es fácil de escalar?**
R: Muy fácil. Solo añade más ubicaciones y repite el modelo.

---

**¡Presentación 100% lista! 🎉**

**Archivos que llevarte:**
1. Este archivo (MAPA_MENTAL.md)
2. RESUMEN_EXPOSICION.md (flash cards)
3. Link a GitHub: https://github.com/cristhekill123/pampas_agua
4. URL local para demo: http://127.0.0.1:5000
