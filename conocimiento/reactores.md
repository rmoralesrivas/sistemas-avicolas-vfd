# Reactores de línea para grupos de variadores

## Equipo usado en Palmilla 3 y 4
- **TCI KDRF28H:** 208/240 V, **75 A máx.**, 25 HP, High Z (5 %), frame F. Etiqueta: 40 °C de ambiente, manual TCI #30895.
- **Regleta Curtis Serie 71000:** 86 A (UL) / 85 A (CSA), 600 V. Calibre de 1 AWG (solo 7 y 19 hilos) y de 2 a 22 AWG; entrada máx. .306" (~7.8 mm).
  Torque: 1–4 AWG = 35 lb-in (3.95 Nm) · 6–14 AWG = 30 lb-in · 16–20 AWG = 25 lb-in · 22 AWG = 20 lb-in.
- TCI pide conductores de cobre de 75 °C (dimensionar con la columna de 75 °C aunque el cable sea de 90 °C).

## Criterios de diseño
- **Un reactor por grupo de variadores es válido** y económico, si se dimensiona por la suma de las corrientes de entrada reales.
- **El reactor no debe saturarse.** El núcleo con entrehierro trabaja en la zona lineal; si se satura, cae la inductancia, deja de filtrar armónicos y suben las pérdidas, el calor y la vibración.
- **El % de impedancia es respecto a la corriente nominal:** un reactor muy sobredimensionado filtra menos con la carga real. Dimensionar cerca de la carga es correcto, **pero dejar margen**: ~80 % de la corriente máxima en operación continua.
- **Reparto en dos reactores por galpón** (p. ej. 7 + 7 extractores): da margen y evita que una falla deje sin ventilación todo el galpón.
- **Coordinación de protecciones:** el breaker debe proteger al elemento más débil del circuito (reactor, regleta, conductor). Un breaker de 175 A no protege a un reactor de 75 A ni a una regleta de 86 A.

## Conexión a la regleta
- El RV-K es **clase 5 (hilo fino)**: en borne de tornillo necesita **puntera del calibre real**, crimpada con la herramienta y matriz correctas.
- **No forzar un conductor más grueso que la regleta.** 35 mm² está en el límite de la Curtis 71000 y una puntera correcta de 35 mm² no entra. Solución: tramo de transición (borne o barra intermedia → 16–25 mm² con puntera correcta) o un reactor con terminal de ojo.
- Sujetar los cables para que no hagan palanca sobre el borne (la vibración del reactor se suma).
- Torque con desarmador dinamométrico y **retorque a las 2–4 semanas**.
- **Aterrizar el núcleo** con un conductor dedicado y contacto metal con metal.

## Cómo verificar un reactor en campo
- **Reactancia por fase:** caída de voltaje en cada bobina (A1–A2…) ÷ corriente de esa fase. Comparar entre fases y con un reactor sano.
- **Temperatura de bobinas a la misma corriente:** comparar entre unidades o lotes.
- **Vibración:** revisar el apriete de los pernos del núcleo y del montaje.
- **Código de etiqueta (lote):** anotarlo siempre en la puesta en marcha.
