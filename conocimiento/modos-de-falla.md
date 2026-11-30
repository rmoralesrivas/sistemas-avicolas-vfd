# Catálogo de modos de falla

Cada fila: qué falla, por qué, cómo se detecta antes de que cause daño y cómo se previene. Agregar una fila cada vez que un caso enseñe algo nuevo.

| # | Modo de falla | Causas | Detección temprana | Prevención | Casos |
|---|---|---|---|---|---|
| MF-01 | **Falso contacto en bornes de potencia** (reactor, breaker, variador) | Apriete insuficiente; relajación por ciclos térmicos; vibración; puntera en conductor grueso; corrosión | Termografía con carga; ΔT entre fases; decoloración; olor | Torque del fabricante con torquímetro; **retorque a las 2–4 semanas** y luego periódico; terminal adecuado al calibre; antioxidante | Palmilla 3 (G11, G10) |
| MF-02 | **Corrosión del cobre (cardenillo)** | Amoníaco, humedad, polvo de las naves | Inspección visual; termografía | Tableros sellados y con filtros; aire limpio; terminales estañados; antioxidante | Palmilla 3 |
| MF-03 | **Regleta sobre fuente de calor** | Regleta montada sobre bobinas a 85–95 °C | Termografía de la regleta | Revisar especificación del reactor; terminales de ojo atornillados; separación del calor | Palmilla 3 |
| MF-04 | **Vibración/zumbido creciente del reactor** | Más corriente; armónicos; desbalance o pérdida de fase; pernos del núcleo/montaje flojos | Inspección auditiva; medición de corriente por fase | Apriete de núcleo y montaje; analizador de red; montaje con amortiguación | Palmilla 3 |
| MF-05 | **Pérdida de fase / desbalance en la acometida** | Transformador, fusibles de la distribuidora, conexiones aguas arriba | Analizador de red; alarmas del variador | Relevador de falla de fase en el tablero general con alarma | Palmilla 3 (por confirmar) |
| MF-06 | **Punto único de falla por galpón** | Un breaker/reactor alimenta toda la ventilación del galpón | Revisión de diseño | Dividir en al menos dos grupos por galpón; alarma por pérdida de ventilación | Palmilla 3 (por confirmar) |
| MF-07 | **Falla sin detección oportuna** | Sin alarma de falta de energía o alta temperatura; alarmas sin destinatario | Prueba periódica de alarmas | Alarmas redundantes (sirena + celular); protocolo de respuesta; cortinas de emergencia | Palmilla 3 (por confirmar) |
| MF-08 | **Conductor más grueso que la regleta** | 35 mm² (clase 5) en regleta Curtis 71000 (máx. ~2 AWG, entrada 7.8 mm): la puntera correcta no entra → puntera reducida, hilos recortados o aplastados | Revisar el calibre del cable frente al rango de la regleta en el diseño; inspección de la puntera | Tramo de transición con calibre compatible; reactor con terminal de ojo; sujetar el cable | Palmilla 3 |
| MF-09 | **Lote de reactores con comportamiento anómalo** (sospecha) | Variación de fabricación: inductancia/entrehierro, apriete del núcleo, impregnación del barniz | Vibración y temperatura distintas a las de un proyecto idéntico; reactancia por bobina; código de etiqueta | Registrar el lote en la puesta en marcha; comparar contra la referencia; reclamar al fabricante | Palmilla 3 (lote 25134) vs Palmilla 4 (24151) — en consulta con TCI |
| MF-10 | **Reactor sin margen** | Carga real ≈ corriente máxima del reactor (72 A medidos en un KDRF28H de 75 A) | Corriente por fase a plena ventilación | Dimensionar al ~80 %; dividir la carga en dos reactores | Palmilla 3 y 4 |
| MF-11 | **Breaker que no protege al elemento más débil** | Breaker de 175 A aguas arriba de un reactor de 75 A y una regleta de 86 A | Revisión de diseño | Coordinar la protección con el reactor y la regleta | Palmilla 3 y 4 |

## Ideas para evaluar en el diseño
- Señal de "falla de variador" o "pérdida de fase" llevada al controlador de clima como alarma.
- Termografía como entregable de la puesta en marcha (línea base) y a los 30 días.
- Sensores de temperatura en bornes críticos (etiquetas térmicas o sensores inalámbricos) en sistemas grandes.
