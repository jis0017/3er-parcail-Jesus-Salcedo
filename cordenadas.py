import pandas as pd
from geopy.geocoders import Nominatim
import time
import re

# -----------------------------
# 1. Cargar los dos archivos
# -----------------------------
rest = pd.read_excel("RESTAURANTES.xlsx")
ropa = pd.read_excel("Tiendas_Ropa.xlsx")

# Normalizar nombres de columnas
rest = rest.rename(columns={"Domicilio": "Direccion"})
ropa = ropa.rename(columns={"Domicilio": "Direccion"})

# Unir ambos datasets
df = pd.concat([rest[["Direccion"]], ropa[["Direccion"]]], ignore_index=True)

# -----------------------------
# 2. Funciones para extraer CP y colonia
# -----------------------------

def extraer_cp(texto):
    if pd.isna(texto):
        return None
    cp = re.findall(r"\b\d{5}\b", texto)
    return int(cp[0]) if cp else None

def extraer_colonia(texto):
    if pd.isna(texto):
        return "Centro"
    
    texto = texto.lower()

    colonias = [
        "sagrado corazón", "centro", "loma dorada", "san juan",
        "residencial del parque", "jardines", "santuario"
    ]

    for col in colonias:
        if col in texto:
            return col.title()

    return "Centro"

# Aplicar funciones
df["CodPostal"] = df["Direccion"].apply(extraer_cp)
df["Zona"] = df["Direccion"].apply(extraer_colonia)

# -----------------------------
# 3. Geocodificación
# -----------------------------
geolocator = Nominatim(user_agent="zapotlanejo_geocoder")

latitudes = []
longitudes = []

for direccion in df["Direccion"]:
    try:
        query = f"{direccion}, Zapotlanejo, Jalisco, México"
        location = geolocator.geocode(query)

        if location:
            latitudes.append(location.latitude)
            longitudes.append(location.longitude)
        else:
            latitudes.append(None)
            longitudes.append(None)

    except:
        latitudes.append(None)
        longitudes.append(None)

    time.sleep(1)  # evitar bloqueo

df["Latitud"] = latitudes
df["Longitud"] = longitudes

# -----------------------------
# 4. Guardar archivo final
# -----------------------------
df.to_excel("sucursales_con_coordenadas.xlsx", index=False)

print("Proceso completado. Archivo generado: sucursales_con_coordenadas.xlsx")
