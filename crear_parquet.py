# Este archivo creará la unión de todos los meses en un archivo de menor peso sin saturar la memoria
# de 1G que tiene streamlit cloud. Localmente funcionaba porque la buena RAM del pc.

import pandas as pd
import os

PATH =""

meses = [
    ("01", "Enero"), ("02", "Febrero"), ("03", "Marzo"),
    ("04", "Abril"), ("05", "Mayo"), ("06", "Junio"),
    ("07", "Julio"), ("08", "Agosto"), ("09", "Septiembre"),
    ("10", "Octubre"), ("11", "Noviembre"), ("12", "Diciembre")
]

print("Iniciando la conversión de CSV a Parquet...")
dfs = []

for num, mes in meses:
    ruta = PATH + f"clean_data/{num}_Importaciones_2025_{mes}.csv"
    print(f"Procesando {ruta}")

    try:
        df_mes = pd.read_csv(ruta, encoding="utf-8", sep=",")
        df_mes["MES"] = mes
        df_mes["NUM_MES"] = int(num)
        dfs.append(df_mes)
    except FileNotFoundError:
        print(f"Archivo no encontrado: {ruta}")
    except ValueError as e:
        print(f"Error: {e}")

if dfs:
    print("Concatenando todos los meses...")
    df_total = pd.concat(dfs, ignore_index=True)

    ruta_salida = "data/importaciones_2025.parquet"
    print(f"Guardando el archivo consolidado como {ruta_salida}...")

    df_total.to_parquet(ruta_salida, engine="pyarrow", index=False)

    print("¡Proceso completado con éxito!")
else:
    print("No se procesó ningún archivo.")
