import math
import copy

class PerceptronModel:
    """Modelo explicable simple para predecir disponibilidad de agua.

        Entradas esperadas (nombres):
            - rainfall (mm)
            - temperature (C)
            - reservoir_level (0-100 percent)
      - days_since_rain (days)
      - consumption (0=low,1=medium,2=high)
      - soil_moisture (0-100 percent)

    Salida: dict con keys: probability (0-1), label (4 niveles), contributions, trend, future (naive projection)
    """

    def __init__(self):
        # pesos iniciales tunables por característica
        self.weights = {
            'rainfall': 1.2,
            'temperature': -0.5,
            
            'reservoir_level': 1.3,
            'days_since_rain': -0.8,
            'consumption': -1.5,
            'soil_moisture': 0.6,
        }
        self.bias = 0.0

    def _sigmoid(self, x):
        return 1.0 / (1.0 + math.exp(-x))

    def _normalize(self, inputs):
        # normaliza entradas a rango 0..1
        out = {}
        r = inputs.get('rainfall', 0.0)
        out['rainfall'] = min(max(r / 100.0, 0.0), 1.0)

        t = inputs.get('temperature', 20.0)
        # temperatura esperada entre -10..40 -> map to 0..1
        out['temperature'] = (t + 10) / 50.0
        out['temperature'] = min(max(out['temperature'], 0.0), 1.0)

        res = inputs.get('reservoir_level', 0.0)
        out['reservoir_level'] = min(max(res / 100.0, 0.0), 1.0)

        d = inputs.get('days_since_rain', 0)
        # más días sin lluvia reduce la normalización (invertimos)
        out['days_since_rain'] = 1.0 - min(max(d / 30.0, 0.0), 1.0)

        c = inputs.get('consumption', 0)
        # consumo: 0=low,1=medium,2=high -> map 0..1 where mayor consumo reduce disponibilidad
        out['consumption'] = min(max(c / 2.0, 0.0), 1.0)

        sm = inputs.get('soil_moisture', 0.0)
        out['soil_moisture'] = min(max(sm / 100.0, 0.0), 1.0)

        return out

    def _label_from_prob(self, p):
        # Definimos 4 niveles usando umbrales
        if p >= 0.8:
            return 'ABUNDANTE'
        if p >= 0.6:
            return 'NORMAL'
        if p >= 0.4:
            return 'BAJA'
        return 'CRÍTICA'

    def _trend(self, norm):
        # Regla heurística sencilla para tendencia
        if norm['rainfall'] > 0.3 or norm['reservoir_level'] > 0.6:
            return 'AUMENTANDO'
        if norm['rainfall'] < 0.2 and (norm['days_since_rain'] < 0.4 and norm['consumption'] > 0.6 or norm['reservoir_level'] < 0.3):
            return 'DISMINUYENDO'
        # por defecto
        return 'ESTABLE'

    def predict(self, inputs):
        """inputs: dict con nombres. Devuelve dict con explicaciones."""
        # proteger copia
        inputs = copy.deepcopy(inputs)
        norm = self._normalize(inputs)

        # suma ponderada
        s = self.bias
        contributions = {}
        for k, w in self.weights.items():
            v = norm.get(k, 0.0)
            contributions[k] = w * v
            s += contributions[k]

        prob = self._sigmoid(s)
        label = self._label_from_prob(prob)
        trend = self._trend(norm)

        # proyección simple para próximos 4 días (naive)
        future = []
        rain = norm['rainfall']
        days = (1 - norm['days_since_rain']) * 30
        for i in range(1, 5):
            # simulamos descenso ligero de lluvia si no hay aporte
            rain_f = max(rain - 0.05 * i, 0.0)
            norm_f = dict(norm)
            norm_f['rainfall'] = rain_f
            norm_f['days_since_rain'] = max(norm_f['days_since_rain'] - 0.03 * i, 0.0)
            s_f = self.bias
            for k, w in self.weights.items():
                v = norm_f.get(k, 0.0)
                s_f += w * v
            p_f = self._sigmoid(s_f)
            future.append({'day': i, 'probability': p_f, 'label': self._label_from_prob(p_f)})

        return {
            'probability': prob,
            'label': label,
            'contributions': contributions,
            'trend': trend,
            'normalized': norm,
            'future': future,
            'inputs': inputs,
        }
