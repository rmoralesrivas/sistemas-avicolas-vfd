# Informe interno — Falla por falso contacto, galpón 11
**Proyecto:** Palmilla 3 · **Cliente final:** Pollo Cibao · **Venta:** ACS · **Instalación:** Yerson Morales  
**Suministro Tecnodom (Ricardo):** variadores LS, reactores TCI, diseño de solución y programación  
**Estado:** BORRADOR INTERNO — no presentar al cliente · Última actualización: 25 nov 2026

> Documento de trabajo interno y confidencial. Separa **hechos confirmados**, **observaciones de la evidencia** e **hipótesis**. Nada de aquí se envía a terceros sin revisión legal/aseguradora de ACS.

---

## 1. Resumen
El sábado 21 nov 2026, ~10:00 am, un falso contacto en la regleta de entrada del reactor TCI del galpón 11 quemó un conductor y dejó al galpón sin ventilación (alcance exacto por confirmar). Mortandad reportada: ~40,000 pollos en etapa final. La granja avisó el martes 24 nov.

La causa directa más probable es una **conexión con resistencia alta que se degradó progresivamente** (apriete insuficiente o perdido + terminal tipo puntera + calor de las bobinas + vibración + ambiente corrosivo). La termografía posterior muestra que **el galpón 10 tiene un conductor en el mismo patrón** (90–96 °C) y otros puntos deben verificarse.

La mortandad no depende solo de la falla eléctrica: depende de **cuánto tardó en detectarse y atenderse** y de si existían alarmas y respaldos de ventilación. Ese es el eje de la defensa, sin negar el falso contacto.

## 2. Cronología
| Fecha / hora | Evento | Fuente | Estado |
|---|---|---|---|
| ≈ jun 2026 | Instalación y puesta en marcha (Yerson) | Ricardo | Confirmar fecha exacta y actas |
| jun–nov 2026 | "Eventos" con el transformador general | Yerson | **Pendiente:** tipo, fechas, registros |
| jun–nov 2026 | Aumento marcado de vibración/zumbido en muchos reactores | Yerson | Pendiente: cuáles y desde cuándo |
| Sáb 21 nov, ~10:00 | Falla en galpón 11: conductor quemado en regleta del reactor | Granja | Confirmar hora de detección y de restablecimiento |
| 21–24 nov | — | — | **Hueco de 3 días sin aviso.** ¿Quién intervino el tablero? |
| Mar 24 nov | Aviso a ACS / Yerson | Ricardo | Confirmado |
| Posterior, ~6:20–6:35 pm | Termografía de los 11 galpones (HIKMICRO, ε 0.95, 1 m) y fotos | Yerson | Confirmar fecha |
| Posterior | Yerson encuentra varias conexiones flojas en otros tableros | Yerson | Listar cuáles |

## 3. Sistema involucrado (por galpón)
- Breaker termomagnético **Terasaki TemBreak E250-SF, 175 A, 3 polos** (foto F08).
- Reactor de línea **TCI** con regleta doble de bornes (6 posiciones: entrada y salida; nivel inferior = puntas de bobina, nivel superior = conductor externo).
- Conductores externos con **terminales tipo puntera** (pin) en la regleta del reactor y terminal de ojo en el breaker.
- Aguas abajo: variadores LS (S100 en este proyecto). **Pendiente:** cuántos y de qué potencia alimenta cada reactor; modelo TCI exacto; corriente medida por fase.

## 4. Evidencia y observaciones
### 4.1 Fotos (`evidencias/fotos/`)
- **F01, F04, F11, F13:** primer borne de la regleta (fila superior) fundido y carbonizado; el conductor ya no está. Corresponde al tablero con punteras beige y cinta azul.
- **F15:** el mismo tablero con solo 5 conductores en la regleta: es el **galpón 11** tras retirar el cable dañado. Se ve un cable negro haciendo un lazo sobre el reactor: **confirmar qué es** (¿puente provisional?).
- **F05 y F15:** **cardenillo (corrosión verde)** en el conductor del borne izquierdo del breaker. Si ese conductor es el que va al borne quemado, **el mismo conductor tuvo problemas en ambos extremos** → refuerza la hipótesis de corrosión y resistencia de contacto en esa fase. **Verificar.**
- **F12, F14:** conductor retirado: aislamiento carbonizado en un tramo largo y cobre oscurecido. Indica **calentamiento sostenido**, no un evento instantáneo; el calor viajó por el conductor desde el punto de contacto.
- **F03, F06, F07, F09, F10:** otro(s) tablero(s) con punteras negras, 6 conductores, sin daño visible; mucho polvo y pelusa.

### 4.2 Termografía (`evidencias/termografia/`)
Tomada al final de la tarde (~6:20–6:35 pm), **con los extractores en operación** → valores representativos de carga real. Mínimo de escala ≈ 31–36 °C (aire interior del tablero).

| Galpón | Máx. (°C) | Dónde está el máximo | Lectura |
|---|---|---|---|
| 1 | 93.5 | Bobinas | Revisar |
| 2 | 72.7–72.9 | Bobinas | Más frío; ¿menor carga? |
| 3 | 88.0 | Bobinas | — |
| 4 | 84.2 | Bobinas | — |
| 5 | 93.9 | Bobinas | Revisar |
| 6 | 86.7 | Bobinas | — |
| 7 | 84.8–86.4 | Bobinas | — |
| 8 | 82.9–83.2 | Bobinas; centro 56–58 °C en bornes del breaker | Revisar bornes |
| 9 | 89.0–91.3 | Bobinas; cables 56.6 °C en el centro | — |
| **10** | **90.7–96.4** | **Conductor entre breaker y reactor (centro 67.1 °C)** | **URGENTE: mismo patrón que el 11** |
| 11 | ~88.4–89.7 (valores estimados "~") | Bobinas | Posterior a la reparación |

Notas:

- Las bobinas a 85–96 °C en superficie (≈55–60 °C sobre el aire del tablero) pueden estar dentro de lo admisible para el aislamiento del TCI, pero **la regleta está montada encima de esa fuente de calor**: el plástico se relaja y el borne pierde presión de apriete con los ciclos térmicos.
- Con ε = 0.95 la cámara **subestima** la temperatura de tornillos y terminales metálicos brillantes.
- Las imágenes son de ángulos distintos y no hay corriente medida por fase: no permiten aún una comparación ΔT entre fases con criterio NETA (ver `conocimiento/termografia.md`).

## 5. Análisis de causa (hipótesis jerarquizadas)
**Causa directa (alta probabilidad):** falso contacto en el borne de entrada del reactor, galpón 11 → resistencia de contacto creciente → calentamiento progresivo → fusión del borne y del conductor → pérdida de fase.

**Factores contribuyentes:**

1. **Apriete insuficiente o perdido.** Yerson encontró conexiones flojas en otros tableros después del evento. Sea por apriete inicial o por relajación, **no hubo un retorque programado** a las pocas semanas de operación.
2. **Terminal tipo puntera en conductor grueso** dentro de un borne de tornillo: poca área de contacto y sensible a la relajación. Verificar qué especifica TCI para ese calibre (terminal, torque).
3. **Calor de las bobinas** transmitido a la regleta (fluencia del plástico).
4. **Vibración del reactor.** Real y relevante para el aflojamiento. Su aumento puede venir de: más corriente, armónicos, **desbalance o pérdida de fase del transformador**, o pernos del núcleo/montaje flojos.
5. **Ambiente avícola:** amoníaco, humedad y polvo → corrosión del cobre (cardenillo confirmado).
6. **Calidad de energía.** Si los "eventos" del transformador fueron desbalances o pérdidas de fase, las fases restantes cargan más corriente y se calientan. El sobrevoltaje por sí solo afecta poco al reactor (está en serie y responde a la corriente).

**Sobre la mortandad (fuera de lo eléctrico):**

- Falla a las 10:00 am de un sábado: normalmente hay personal. ¿Cuánto tardó la detección?
- Pollo en etapa final: el más sensible al estrés por calor.
- ¿Había alarmas (falta de energía, alta temperatura), cortinas de emergencia y respaldo de ventilación? ¿Funcionaron?

## 6. Vulnerabilidades propias (para conocerlas antes que el perito)
- **Punto único de falla:** si un breaker y un reactor alimentan todos los variadores del galpón, la pérdida de una fase puede detener toda la ventilación. Revisar qué se acordó con ACS/granja.
- **Falta de plan de mantenimiento entregado** (retorque, termografía, limpieza), si es el caso.
- **Conexiones flojas encontradas** después del evento.
- **Protección por pérdida de fase de entrada** en los S100: ¿estaba habilitada? Si estaba, el variador dispara y para el extractor (comportamiento correcto, pero debe haber alarma). Si no, el variador pudo seguir operando con un rizado alto en el bus DC.

## 7. Datos pendientes
- [ ] Edad (días) y peso del lote
- [ ] Hora de detección y de restablecimiento; quién atendió
- [ ] ¿Se detuvieron todos los extractores del galpón o solo una parte?
- [ ] Registros del controlador de clima: temperatura interna, alarmas, destinatarios
- [ ] Cortinas de emergencia y ventilación de respaldo: ¿existen?, ¿actuaron?
- [ ] Historial de fallas de los S100 del galpón 11
- [ ] Topología: variadores por reactor, potencias, modelo TCI, corriente por fase
- [ ] Tipo y fechas de los eventos del transformador; registros de la distribuidora
- [ ] Actas de puesta en marcha, torques aplicados, plan de mantenimiento entregado
- [ ] Alcance del contrato de ACS: garantía y mantenimiento
- [ ] Cadena de custodia del cable y borne quemados (21–24 nov)
- [ ] Fecha exacta de la termografía; identificar el galpón de cada foto F01–F15
- [ ] ¿Qué es el cable en lazo de la foto F15?

## 8. Acciones inmediatas recomendadas
1. **Galpón 10:** desenergizar, revisar y rehacer la conexión del conductor caliente; reapretar todo el tablero.
2. **Los 11 galpones:** retorque al valor del fabricante (breaker y reactor), limpieza, revisión de corrosión; rehacer los terminales con cardenillo hasta cobre limpio; aplicar compuesto antioxidante.
3. Revisar los pernos del núcleo y de montaje de los reactores con vibración marcada.
4. Analizador de calidad de energía una semana en el tablero general (desbalance, huecos, sobretensiones, armónicos).
5. Nueva termografía a plena carga, con la misma geometría en todos los galpones, y medición de corriente por fase.
6. Conservar las piezas dañadas y documentar quién las tiene.
7. ACS: avisar a su aseguradora y consultar a un abogado antes de comunicar algo por escrito al cliente.

---

## 9. Actualización — 26 a 30 nov 2026
**Equipos identificados (fotos F16–F19):**
- Reactor **TCI KDRF28H** (208/240 V, **75 A máx.**, High Z), código de etiqueta **25134**.
- Regleta **Curtis Serie 71000**: 86 A UL, calibre máx. ~2 AWG (1 AWG solo de 7/19 hilos), entrada .306"; torque 35 lb-in para 1–4 AWG.
- Conductor **RV-K de 35 mm²** (clase 5, hilo fino).

**Hallazgos:**
- **Galpón 10, L3 (entrada al reactor):** 96.5 °C en el cable con corrientes similares en las tres fases → resistencia localizada (conexión, hilos rotos o empalme bajo la cinta). Por encima del límite del RV-K (90 °C en el conductor).
- **35 mm² no cabe bien en la Curtis 71000:** una puntera correcta de 35 mm² no entra → probable puntera reducida o aplastada → área de contacto real menor. El cable grueso además hace palanca sobre el borne.
- **Carga:** 14 × 2 HP + 4 × ½ HP + 1 HP + 2 × ¾ HP (1φ); máximo medido 72 A por fase (confirmado por Yerson) = 96 % del máximo del KDRF28H; los motores de comedero no pasan de 0.4 A. Dentro de la especificación, pero sin margen.
- **Breaker de 175 A:** protege al cable de 35 mm², no al reactor (75 A) ni a la regleta (86 A).
- **Palmilla 4 (mismo diseño, 2+ años, lote 24151):** sin vibración, bobinas más frías, barniz uniforme → **hipótesis de lote defectuoso** (Yerson). Alternativa: diferencias de alimentación o de carga. Ver `../pollo-cibao_palmilla-4/`.

**Documentos generados (Claude Docs):**
- Informe técnico ACS → cliente: https://claude.ai/artifact/DiUNKCHoizsLcNNHsopoSs
- Technical Inquiry → TCI (Xmarts Dominicana): https://claude.ai/artifact/GTMDKzMznm8cTy3eGy5jrP

**Siguiente paso:** medición comparativa P3/P4 (corriente, caída por bobina, temperatura) y registro de calidad de energía.

**30 nov 2026:** consulta técnica enviada a Tech-support@Transcoil.com con copia a Xavier Riveroll (TCI), por recomendación de Xavier. PDF: `TCI_Technical_Inquiry_KDRF28H_Lot25134.pdf`. Pendiente: respuesta de TCI.

**4 dic 2026:** recordatorio a TCI en el mismo hilo, sin respuesta hasta ese momento. Corrección enviada: son **12 naves / 12 reactores KDRF28H del lote 25134** (no 11); la corriente máxima de **72 A por fase** se confirma. Se informó a TCI que los reactores siguen en servicio, vigilados y **sin modificaciones hasta su evaluación** (se conservan tal como se encontraron, para no comprometer una posible garantía). No abrir, ajustar ni cambiar reactores sin avisar a TCI; el reapriete y la limpieza de las conexiones de los cables sí se permiten.

**4 dic 2026 (tarde):** Xavier Riveroll informa que habló con soporte técnico de TCI; responderán a más tardar el lunes 7 dic a mediodía.

## 10. Respuesta de TCI — 7 dic 2026 (Ticket #26320)
De tech-support@transcoil.com, con copia a Xavier Riveroll y Samuel Kirchner (Allient).
- KDRF28H: aislamiento **Clase N (200 °C absolutos)**, ambiente 40 °C. A 72 A opera "muy cerca de su corriente nominal"; 93.9 °C de superficie "no es preocupante" y no se considera sobrecalentamiento.
- La vibración y el zumbido son normales en reactores (como en transformadores).
- Los códigos de etiqueta (25134 / 24151) son la **fecha de fabricación**.
- Inductancia con **tolerancia de ±10 %**. Plano 107515-3DG: **226 µH**, 74.8 A motor / 75 A máx., 151 W de pérdidas.
- No conocen problemas con el KDRF28H.
- Prueba de campo: guía "ReactorDCInsulationResistanceTest" (adjunta en su correo).
- Ofrecen RMA para probar una unidad, aclarando que 93.9 °C es normal.
- Pregunta 6 (terminación con conductor de hilo fino): solo remiten al plano; el plano no tiene notas sobre punteras ni hilo fino.
- Regleta de repuesto: **TCI P/N 19324**. Ofrecen revisar el registro de calidad de energía del tablero general.

**Prueba de reactancia en campo:** X = 2π·60·226 µH ≈ 0.085 Ω. A 72 A, la caída esperada por bobina es ≈ 6.1 V (5.5–6.7 V con ±10 %). Medir A1–A2, B1–B2 y C1–C2 con carga y comparar el Núcleo 3 con el Núcleo 4.

**Informe final enviado al cliente:** `informes-terceros/2026-11-30_Informe_ACS_final_enviado_Lucas.pdf` (Lucas, 30 nov). Es en esencia el texto de Yerson, con formato nuevo y pocos cambios de redacción; no incorpora los cambios del consolidado del 1 dic. Dice 61 A medidos (Figura 6: 61.1 / 60.6 A), mientras que a TCI se le informaron 72 A.
