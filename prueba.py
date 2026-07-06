import pandas as pd
from sklearn.linear_model import LinearRegression

class ModeloConsumo:
    def __init__(self):
        # Datos de entrenamiento
        self.datos = {
            "habitantes": [2, 3, 4, 4, 5, 5, 6, 6, 7, 8],
            "dispositivos": [2, 3, 4, 5, 6, 7, 8, 8, 10, 12],
            "autos": [0, 0, 1, 1, 1, 2, 2, 2, 2, 3],
            "cargadores": [0, 0, 1, 1, 1, 2, 2, 2, 2, 3],
            "consumo": [140, 165, 210, 225, 260, 320, 360, 380, 430, 510]
        }
        self.df = pd.DataFrame(self.datos)
        self.modelo = LinearRegression()

    def entrenar_modelo(self):
        # Separar variables X y y, y entrenar
        X = self.df[["habitantes", "dispositivos", "autos", "cargadores"]]
        y = self.df["consumo"]
        self.modelo.fit(X, y)

    def predecir_consumo(self, datos_vivienda):
        # Hacer la prediccion
        prediccion = self.modelo.predict(datos_vivienda)
        return round(prediccion[0], 2)


if __name__ == '__main__':
    # Crear el objeto
    ModelPoo = ModeloConsumo()
    
    # Entrenar modelo
    ModelPoo.entrenar_modelo()
    
    # Datos de la nueva vivienda a predecir
    nueva_vivienda = [[5, 8, 2, 2]]
    
    # Calcular y mostrar resultado
    resultado = ModelPoo.predecir_consumo(nueva_vivienda)
    print("consumo estimado", resultado, "KWh")