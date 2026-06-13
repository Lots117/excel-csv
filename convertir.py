import os
import pandas as pd

# Crear carpeta de salida
output_folder = "convertidos"
os.makedirs(output_folder, exist_ok=True)

# Buscar archivos .xlsx
xlsx_files = [f for f in os.listdir() if f.endswith('.xlsx')]

# Contador
convertidos = 0

for archivo in xlsx_files:
    try:
        # Leer archivo Excel
        df = pd.read_excel(archivo)

        # Crear nombre de salida .csv
        nombre_salida = os.path.splitext(archivo)[0] + '.csv'
        ruta_salida = os.path.join(output_folder, nombre_salida)

        # Guardar como .csv con codificación UTF-8
        df.to_csv(ruta_salida, index=False, encoding='utf-8-sig')
        convertidos += 1
    except Exception as e:
        print(f"❌ Error al convertir {archivo}: {e}")

# Resultado final
print(f"\n✅ {convertidos} archivo(s) convertido(s) correctamente.")
print(f"🗂️ Archivos guardados en: ./{output_folder}")
input("\nPresiona ENTER para salir...")
