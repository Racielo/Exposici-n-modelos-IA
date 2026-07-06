import pandas as pd
from sklearn.linear_model import LinearRegression
import warnings

# Silenciamos la advertencia amarilla en la terminal
warnings.filterwarnings("ignore", category=UserWarning)

class GestorDatos:
    def __init__(self):
        self.datos = {
            "habitantes": [2, 3, 4, 4, 5, 5, 6, 6, 7, 8],
            "dispositivos": [2, 3, 4, 5, 6, 7, 8, 8, 10, 12],
            "autos": [0, 0, 1, 1, 1, 2, 2, 2, 2, 3],
            "cargadores": [0, 0, 1, 1, 1, 2, 2, 2, 2, 3],
            "consumo": [140, 165, 210, 225, 260, 320, 360, 380, 430, 510]
        }
        self.df = pd.DataFrame(self.datos)
        
    def obtener_caracteristicas(self):
        return self.df[["habitantes", "dispositivos", "autos", "cargadores"]]
        
    def obtener_objetivo(self):
        return self.df["consumo"]


class ModeloConsumo:
    def __init__(self):
        self.modelo = LinearRegression()
        
    def entrenar(self, X, y):
        self.modelo.fit(X, y)
        
    def predecir_consumo(self, datos_vivienda):
        return self.modelo.predict(datos_vivienda)


if __name__ == '__main__':
    manejador_datos = GestorDatos()
    modelo = ModeloConsumo()
    
    X = manejador_datos.obtener_caracteristicas()
    y = manejador_datos.obtener_objetivo()
    
    modelo.entrenar(X, y)
    
    nueva_vivienda = [
        [5, 8, 2, 2]
    ]
    
    prediccion = modelo.predecir_consumo(nueva_vivienda)
    
    print(
        "consumo estimado",
        round(prediccion[0], 2),
        "KWh"
    )