# Airbnb Listings in Barcelona — Geographical Distribution Analysis

Proyecto personal de portfolio de análisis de datos. No es un encargo de cliente ni trabajo para Airbnb.

## Objetivo
Analizar cómo se distribuyen los anuncios de Airbnb en Barcelona por distrito y barrio, qué precios medianos se observan, qué tipo de alojamiento predomina y hasta qué punto la oferta está en manos de anfitriones con varios anuncios.

## Datos
- Fuente: Inside Airbnb, snapshot de Barcelona del **17/09/2026**, licencia CC BY 4.0.
- URL: https://data.insideairbnb.com/spain/catalonia/barcelona/2026-09-17/data/listings.csv.gz
- 15.236 anuncios, 10 distritos, 68 barrios.
- El precio consta en el 82,8% de los anuncios; las medianas se calculan solo sobre anuncios con precio.

## Herramientas
Python (pandas, matplotlib), CSV, visualización geográfica por latitud/longitud.

## Hallazgos principales
- **Concentración:** Eixample (5.845 anuncios, 38,4%) y Ciutat Vella (3.254, 21,4%) suman el **59,7%** de la oferta. El barrio con más anuncios es la Dreta de l'Eixample (2.186, 14,3%).
- **Precio:** mediana global de **191 €/noche**. Por distrito, Eixample marca la mediana más alta (233 €) y Nou Barris (74 €) y Sant Andreu (78 €) las más bajas. Ojo: la mediana mezcla pisos enteros y habitaciones.
- **Tipo:** 69,6% piso entero, 29,1% habitación privada.
- **Profesionalización:** el 80,5% de los anuncios pertenece a anfitriones con más de un anuncio y el 63,1% a anfitriones con 5 o más. Solo el 25,3% es Superhost.
- **Disponibilidad:** mediana de 210 días disponibles al año, lo que apunta a oferta activa gran parte del año, no solo alquiler ocasional.
- **Valoración:** mediana 4,73 sobre 5 entre anuncios con reseñas.

## Limitaciones honestas
- Es una foto fija (snapshot), no reservas reales ni ingresos observados.
- El precio falta en el 17,2% y puede variar por fecha; no incluye tasas de limpieza/servicio en todos los casos.
- La disponibilidad no equivale a ocupación.
- Las coordenadas de Airbnb están difuminadas por privacidad; el mapa es orientativo.

## Cómo reproducir
```bash
pip install pandas matplotlib
python analysis.py
```
Genera `charts/*.png`, `output/districts.csv`, `output/neighbourhoods.csv` y `output/results.json`.

## Gráficos geográfico y de burbujas
- `charts/05_district_map.png`: mapa claro por distritos. Cada burbuja está en la posición geográfica mediana de su distrito, su tamaño es el número de anuncios y va etiquetada con anuncios y % del total; a la derecha, ranking con los mismos datos. Eixample (5.845, 38,4%) + Ciutat Vella (3.254, 21,4%) = 59,7%.
- `charts/07_bubble_price_min_nights_reviews.png`: burbuja por barrio (≥30 anuncios). X = precio mediano/noche, Y = noches mínimas exigidas (mediana), tamaño = reseñas acumuladas, color = distrito. **Limitación importante:** Inside Airbnb no contiene reservas reales ni noches alojadas; las reseñas son solo un proxy histórico de demanda y las noches mínimas son la condición del anuncio, no la estancia real. Se ven dos bandas: estancia corta (mediana 2–3 noches, barrios caros del centro) y estancia larga (mediana ≈31 noches, p. ej. el Raval 106 €, la Barceloneta 86 €).
