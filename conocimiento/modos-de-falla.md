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

## Ideas para evaluar en el diseño
- Señal de "falla de variador" o "pérdida de fase" llevada al controlador de clima como alarma.
- Termografía como entregable de la puesta en marcha (línea base) y a los 30 días.
- Sensores de temperatura en bornes críticos (etiquetas térmicas o sensores inalámbricos) en sistemas grandes.
