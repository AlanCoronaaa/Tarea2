import pandas as pd
import seaborn as sns

# Cargar dataset
df = sns.load_dataset("titanic")

# Verificar número de filas y columnas
print("Número de filas:", df.shape[0])
print("Número de columnas:", df.shape[1])

# Identificar variables y tipos
print(df.dtypes)

# Calcular media, mediana y desviación estándar
print(df.describe())

# Conclusiones sobre la distribución de variables
print("Conclusiones:")
print("La edad media de los pasajeros es de", df['age'].mean(), "años.")
print("La mediana de la edad es de", df['age'].median(), "años.")
print("La desviación estándar de la edad es de", df['age'].std(), "años.")

print("La tasa de supervivencia es del", df['survived'].mean() * 100, "%.")