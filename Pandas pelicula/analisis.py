import matplotlib.pyplot as plt
import pandas as pd

# 1. Leer el archivo peliculas.csv
df = pd.read_csv('peliculas.csv')

# 2. Extraer y transformar datos
df_nuevo = df[['titulo', 'genero', 'calificacion']].copy()

# Columna 'clásica' (estrenada antes de 1995)
df_nuevo['clásica'] = df['anio'] < 1995


# Columna 'Apreciación' según los rangos de la tarea
def clasificar(nota):
  if nota > 8.5:
    return 'Excelente'
  elif nota >= 7.0:
    return 'Buena'
  elif nota >= 5.0:
    return 'Regular'
  elif nota >= 3.0:
    return 'Mala'
  else:
    return 'Pésima'


df_nuevo['Apreciación'] = df_nuevo['calificacion'].apply(clasificar)

# Exportar el resultado a un nuevo archivo .csv
df_nuevo.to_csv('peliculas_resultado.csv', index=False)

# 3. Analizar datos y exportar gráficas .png
# Gráfica 1: Promedio de calificación por género
promedio = df_nuevo.groupby('genero')['calificacion'].mean()
plt.figure(figsize=(10, 6))
promedio.plot(kind='bar', color='skyblue', edgecolor='black')
plt.title('Promedio de Calificación por Género')
plt.xlabel('Género')
plt.ylabel('Calificación Promedio')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('generosCalificaciones.png')
plt.close()

# Gráfica 2: Cantidad de películas por género
cantidad = df_nuevo['genero'].value_counts()
plt.figure(figsize=(10, 6))
cantidad.plot(kind='bar', color='salmon', edgecolor='black')
plt.title('Cantidad de Películas por Género')
plt.xlabel('Género')
plt.ylabel('Cantidad de Películas')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('generosCantidad.png')
plt.close()

print('¡Archivos generados con éxito!')
