# Cydonia Explorer Solar v3
Abrir visor_solar.html directamente en Edge/Chrome (WebGL 2).
Simular un sol reproduce 88775 segundos terrestres desde 2023-11-04 00:00 UTC.
Es un intervalo de un sol medio, no necesariamente de medianoche local a medianoche local.
Pausa y deslizador permiten comparar momentos. El modo manual está explícitamente separado.
## Datos
HiRISE DTEED_080970_2210_080535_2210_A01. DTM original 2.003466 m/celda.
Recorte x=650 y=1250 ancho=1450 alto=1500. Datos float32, sin modificar.
NASA/JPL Horizons: observador en Marte, 350.54 E, 40.75 planetocéntrica N;
convertida a 41.084809 geodética usando radios 3396.19 y 3376.2 km.
Altitud observador 0 km sobre el elipsoide. Aproximación de un único vector solar
para todo el recorte de 3 km. Efemérides aparentes sin refracción, cada 5 minutos,
interpolación lineal de elevación y circular de azimut. Se incluye la respuesta
textual completa y la URL exacta. Fecha elegida por adquisición HiRISE 2023-11-04.
## Sombras
Marcha de rayos hacia el Sol sobre el DTM, paso 8 m, tolerancia vertical 1 m,
hasta borde del recorte. Si una muestra supera la altura del rayo, se anula
la iluminación directa. Noche: sin luz solar directa. Luz ambiental meramente visual.
Sin atmósfera, penumbra, curvatura planetaria local ni terreno exterior.
Malla inicial 4 m, opción 2 m; las sombras consultan el raster de 2 m.
No es una simulación radiométrica ni validación de la fotografía histórica exacta.
## Reproducción
Copiar terrain_2m.npy generado por regenerar.py v2 a esta carpeta.
Ejecutar python generar_solar.py (requiere numpy).
El HTML incluye todos los datos necesarios y funciona offline.
Fuentes:
https://www.uahirise.org/dtm/ESP_080970_2210
https://www.uahirise.org/ESP_080970_2210
https://ssd.jpl.nasa.gov/horizons/
https://www.giss.nasa.gov/tools/mars24/help/notes.html
