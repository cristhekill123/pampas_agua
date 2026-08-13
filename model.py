import math
import copy

class ModeloPerceptron:
    """Modelo explicable simple para predecir disponibilidad de agua.

        Entradas esperadas (nombres):
            - lluvia (mm)
            - temperatura (°C)
            - nivel_reservorio (0-100 por ciento)
            - dias_sin_lluvia (días)
            - consumo (0=bajo, 1=medio, 2=alto)
            - humedad_suelo (0-100 por ciento)

    Salida: diccionario con claves: probabilidad (0-1), etiqueta (4 niveles), contribuciones, tendencia, futuro (proyección simple)
    """

    def __init__(self):
        # Pesos iniciales ajustables por característica (importancia de cada variable)
        self.pesos = {
            'lluvia': 1.2,
            'temperatura': -0.5,
            
            'nivel_reservorio': 1.3,
            'dias_sin_lluvia': -0.8,
            'consumo': -1.5,
            'humedad_suelo': 0.6,
        }
        self.sesgo = 0.0  # término independiente en la fórmula

    def _sigmoid(self, x):
        """Función de activación que convierte cualquier valor a probabilidad [0,1]"""
        return 1.0 / (1.0 + math.exp(-x))

    def _normalizar(self, entradas):
        """Normaliza todas las entradas al rango [0,1] para que la red neuronal las entienda"""
        normalizado = {}
        
        # Lluvia: 0-100 mm -> [0,1]
        lluvia = entradas.get('lluvia', 0.0)
        normalizado['lluvia'] = min(max(lluvia / 100.0, 0.0), 1.0)

        # Temperatura: -10 a 40°C -> [0,1]
        temperatura = entradas.get('temperatura', 20.0)
        normalizado['temperatura'] = (temperatura + 10) / 50.0
        normalizado['temperatura'] = min(max(normalizado['temperatura'], 0.0), 1.0)

        # Nivel del reservorio: 0-100% -> [0,1]
        nivel = entradas.get('nivel_reservorio', 0.0)
        normalizado['nivel_reservorio'] = min(max(nivel / 100.0, 0.0), 1.0)

        # Días sin lluvia: invertimos porque más días sin lluvia = menos agua
        dias = entradas.get('dias_sin_lluvia', 0)
        normalizado['dias_sin_lluvia'] = 1.0 - min(max(dias / 30.0, 0.0), 1.0)

        # Consumo: 0=bajo, 1=medio, 2=alto -> [0,1] (más consumo = menos agua disponible)
        consumo = entradas.get('consumo', 0)
        normalizado['consumo'] = min(max(consumo / 2.0, 0.0), 1.0)

        # Humedad del suelo: 0-100% -> [0,1]
        humedad = entradas.get('humedad_suelo', 0.0)
        normalizado['humedad_suelo'] = min(max(humedad / 100.0, 0.0), 1.0)

        return normalizado

    def _etiqueta_desde_probabilidad(self, probabilidad):
        """Clasifica la probabilidad en 4 categorías usando umbrales"""
        if probabilidad >= 0.8:
            return 'ABUNDANTE'  # Mucha agua disponible
        if probabilidad >= 0.6:
            return 'NORMAL'     # Nivel normal
        if probabilidad >= 0.4:
            return 'BAJA'       # Nivel bajo, precaución necesaria
        return 'CRÍTICA'        # Crítico, muy poco agua

    def _calcular_tendencia(self, normalizado):
        """Calcula si el nivel de agua va aumentando, disminuyendo o se mantiene estable"""
        # Si hay lluvia reciente o reservorio está lleno -> aumentando
        if normalizado['lluvia'] > 0.3 or normalizado['nivel_reservorio'] > 0.6:
            return 'AUMENTANDO'
        # Si no hay lluvia, tiempo sin lluvia aumenta, consumo alto y reservorio bajo -> disminuyendo
        if normalizado['lluvia'] < 0.2 and (normalizado['dias_sin_lluvia'] < 0.4 and normalizado['consumo'] > 0.6 or normalizado['nivel_reservorio'] < 0.3):
            return 'DISMINUYENDO'
        # Por defecto se mantiene estable
        return 'ESTABLE'

    def predecir(self, entradas):
        """Realiza la predicción del nivel de agua.
        
        Pasos de la red neuronal:
        1. Normalización: escala todas las entradas a [0,1]
        2. Suma ponderada: z = Σ(peso × entrada) + sesgo
        3. Sigmoid: convierte suma a probabilidad [0,1]
        4. Clasificación: asigna etiqueta según probabilidad
        5. Proyección: calcula predicción para próximos 4 días
        """
        # Hacer copia profunda para no modificar el diccionario original
        entradas = copy.deepcopy(entradas)
        normalizado = self._normalizar(entradas)

        # PASO 1-2: Suma ponderada (z = Σ w·x + b)
        suma = self.sesgo
        contribuciones = {}
        for caracteristica, peso in self.pesos.items():
            valor = normalizado.get(caracteristica, 0.0)
            contribuciones[caracteristica] = peso * valor  # Aporte de esta característica
            suma += contribuciones[caracteristica]

        # PASO 3: Aplicar función sigmoid para obtener probabilidad [0,1]
        probabilidad = self._sigmoid(suma)
        
        # PASO 4: Clasificar en 4 categorías
        etiqueta = self._etiqueta_desde_probabilidad(probabilidad)
        tendencia = self._calcular_tendencia(normalizado)

        # PASO 5: Proyección simple para próximos 4 días
        futuro = []
        lluvia = normalizado['lluvia']
        for dia in range(1, 5):
            # Simulamos descenso ligero de lluvia sin aporte nuevo
            lluvia_futura = max(lluvia - 0.05 * dia, 0.0)
            norm_futura = dict(normalizado)
            norm_futura['lluvia'] = lluvia_futura
            norm_futura['dias_sin_lluvia'] = max(norm_futura['dias_sin_lluvia'] - 0.03 * dia, 0.0)
            
            # Recalcular predicción para este día futuro
            suma_futura = self.sesgo
            for caracteristica, peso in self.pesos.items():
                valor = norm_futura.get(caracteristica, 0.0)
                suma_futura += peso * valor
            
            prob_futura = self._sigmoid(suma_futura)
            futuro.append({
                'dia': dia, 
                'probabilidad': prob_futura, 
                'etiqueta': self._etiqueta_desde_probabilidad(prob_futura)
            })

        return {
            'probabilidad': probabilidad,
            'etiqueta': etiqueta,
            'contribuciones': contribuciones,
            'tendencia': tendencia,
            'normalizado': normalizado,
            'futuro': futuro,
            'entradas': entradas,
        }
