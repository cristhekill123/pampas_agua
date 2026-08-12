from flask import Flask, render_template, request, redirect, url_for
from model import PerceptronModel
from db import init_db, save_prediction, list_recent

import os

app = Flask(__name__, template_folder='templates')

MODEL = PerceptronModel()

# Inicializar la base de datos inmediatamente (compatibilidad con Flask 3+)
init_db()

# Etiquetas de features en español para la plantilla
FEATURE_LABELS = {
    'rainfall': 'Lluvia (mm)',
    'temperature': 'Temperatura (°C)',
    'reservoir_level': 'Nivel del reservorio (%)',
    'days_since_rain': 'Días sin lluvia',
    'consumption': 'Consumo estimado',
    'soil_moisture': 'Humedad del suelo (%)'
}

# Etiquetas amigables para mostrar estado al usuario
DISPLAY_LABELS = {
    'CRÍTICA': 'Caño cerrado',
    'CRITICA': 'Caño cerrado',
    'BAJA': 'Chorro corto',
    'NORMAL': 'Flujo normal',
    'ABUNDANTE': 'Flujo abundante'
}

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    if request.method == 'POST':
        # leer inputs del formulario
        inputs = {
            'rainfall': float(request.form.get('rainfall', 0.0)),
            'temperature': float(request.form.get('temperature', 20.0)),
            'reservoir_level': float(request.form.get('reservoir_level', 50.0)),
            'days_since_rain': float(request.form.get('days_since_rain', 0)),
            'consumption': int(request.form.get('consumption', 1)),
            'soil_moisture': float(request.form.get('soil_moisture', 50.0)),
        }

        result = MODEL.predict(inputs)
        # persistir predicción
        save_prediction(result['inputs'], result['label'], result['probability'], result['trend'])

    recent = list_recent(10)
    # Map label to a visual flow state for the UI
    flow_state = None
    if result:
        lbl = result.get('label','').upper()
        if lbl == 'CRÍTICA' or lbl == 'CRITICA':
            flow_state = 'closed'
        elif lbl == 'BAJA':
            flow_state = 'short'
        elif lbl == 'NORMAL':
            flow_state = 'flow'
        elif lbl == 'ABUNDANTE':
            flow_state = 'abundant'
        else:
            flow_state = 'flow'
        # etiqueta legible y nivel de "piscina" basado en probabilidad
        display_label = DISPLAY_LABELS.get(lbl, result.get('label'))
        pool_level = int(result.get('probability', 0.0) * 100)
        # permitir un mínimo visible cuando hay algo
        if pool_level < 5 and flow_state != 'closed':
            pool_level = 5
    else:
        display_label = None
        pool_level = 0
    return render_template('index.html', result=result, recent=recent, feature_labels=FEATURE_LABELS, flow_state=flow_state, display_label=display_label, pool_level=pool_level)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
