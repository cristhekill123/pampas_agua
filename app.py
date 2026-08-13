from flask import Flask, render_template, request, redirect, url_for
from model import ModeloPerceptron
from db import inicializar_bd, guardar_prediccion, obtener_recientes

import os

aplicacion = Flask(__name__, template_folder='templates')

MODELO = ModeloPerceptron()

# Inicializar la base de datos inmediatamente (compatibilidad con Flask 3+)
inicializar_bd()

# Etiquetas de características en español para la plantilla
ETIQUETAS_CARACTERISTICAS = {
    'lluvia': 'Lluvia (mm)',
    'temperatura': 'Temperatura (°C)',
    'nivel_reservorio': 'Nivel del reservorio (%)',
    'dias_sin_lluvia': 'Días sin lluvia',
    'consumo': 'Consumo estimado',
    'humedad_suelo': 'Humedad del suelo (%)'
}

# Etiquetas amigables para mostrar estado al usuario (etiqueta del modelo -> descripción visual)
ETIQUETAS_VISUALES = {
    'CRÍTICA': 'Caño cerrado',
    'CRITICA': 'Caño cerrado',
    'BAJA': 'Chorro corto',
    'NORMAL': 'Flujo normal',
    'ABUNDANTE': 'Flujo abundante'
}

@aplicacion.route('/', methods=['GET', 'POST'])
def indice():
    resultado = None
    if request.method == 'POST':
        # Leer inputs del formulario
        entradas = {
            'lluvia': float(request.form.get('lluvia', 0.0)),
            'temperatura': float(request.form.get('temperatura', 20.0)),
            'nivel_reservorio': float(request.form.get('nivel_reservorio', 50.0)),
            'dias_sin_lluvia': float(request.form.get('dias_sin_lluvia', 0)),
            'consumo': int(request.form.get('consumo', 1)),
            'humedad_suelo': float(request.form.get('humedad_suelo', 50.0)),
        }

        resultado = MODELO.predecir(entradas)
        # Persistir predicción en la base de datos
        guardar_prediccion(resultado['entradas'], resultado['etiqueta'], resultado['probabilidad'], resultado['tendencia'])

    recientes = obtener_recientes(10)
    
    # Mapear etiqueta a estado visual para la UI (caño + piscina)
    estado_caño = None
    if resultado:
        etiqueta = resultado.get('etiqueta','').upper()
        if etiqueta == 'CRÍTICA' or etiqueta == 'CRITICA':
            estado_caño = 'cerrado'
        elif etiqueta == 'BAJA':
            estado_caño = 'corto'
        elif etiqueta == 'NORMAL':
            estado_caño = 'flujo'
        elif etiqueta == 'ABUNDANTE':
            estado_caño = 'abundante'
        else:
            estado_caño = 'flujo'
        
        # Etiqueta legible y nivel de "piscina" basado en probabilidad
        etiqueta_visual = ETIQUETAS_VISUALES.get(etiqueta, resultado.get('etiqueta'))
        nivel_piscina = int(resultado.get('probabilidad', 0.0) * 100)
        
        # Permitir un mínimo visible cuando hay algo (excepto cuando está cerrado)
        if nivel_piscina < 5 and estado_caño != 'cerrado':
            nivel_piscina = 5
    else:
        etiqueta_visual = None
        nivel_piscina = 0
    
    return render_template(
        'index.html', 
        resultado=resultado, 
        recientes=recientes, 
        etiquetas_caracteristicas=ETIQUETAS_CARACTERISTICAS, 
        estado_caño=estado_caño, 
        etiqueta_visual=etiqueta_visual, 
        nivel_piscina=nivel_piscina
    )

if __name__ == '__main__':
    puerto = int(os.environ.get('PORT', 5000))
    aplicacion.run(host='0.0.0.0', port=puerto, debug=True)
