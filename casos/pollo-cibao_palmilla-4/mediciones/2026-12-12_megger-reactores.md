# Resistencia de aislamiento de los reactores KDRF28H, Palmilla 4 (lote 24151, unos 2 años en servicio), 12 dic 2026

La fuente, la interpretación de las unidades (valores de 3 cifras en MΩ, menores de 10 en GΩ, 5.50 = más de 5.5 GΩ) y el criterio de TCI son los mismos que en Palmilla 3 (ver `casos/2026-11_pollo-cibao_palmilla-3/mediciones/`).

| Nave | B1 (MΩ) | B2 (MΩ) | B3 (MΩ) | Mínimo | Resultado |
|---|---|---|---|---|---|
| 1 | 157 / 150 | 316 / 627 | 609 / 340 | 150 | OK |
| 2 | 378 / 367 | 482 / 171 | 934 / 207 | 171 | OK |
| 3 | 548 / 362 | 333 / 147 | 139 / 321 | 139 | OK |
| 4 | 133 / 142 | 221 / >5.5 GΩ | 213 / 192 | 133 | OK |
| 5 | 165 / 105 | 591 / 178 | 185 / 102 | 102 | En el límite |
| 6 | 120 / 140 | 131 / 100 | 102 / **98** | 98 | En el límite (una lectura < 100) |
| 7 | 104 / 1.12 GΩ | 134 / 171 | 373 / 176 | 104 | En el límite |
| 8 | 149 / 334 | 359 / 208 | 424 / 188 | 149 | OK |
| 9 | 915 / 1.21 GΩ | 1013 / 636 | 578 / 469 | 469 | OK |
| 10 | 273 / 215 | 436 / 433 | 371 / 178 | 178 | OK |
| 11 | **86 / 72** | **66 / 95** | **93** / 173 | **66** | **Por debajo de 100 MΩ en las tres bobinas** |
| 12 | 107 / 150 | 118 / 366 | 190 / 211 | 107 | En el límite |

## Comparación con Palmilla 3 (lote 25134, unos 5 meses)
| | Palmilla 3 | Palmilla 4 |
|---|---|---|
| Mediana de las lecturas | ≈ 2.2 GΩ | ≈ 200 MΩ |
| Lecturas < 100 MΩ | 1 de 69 (nave 12) | 6 de 72 (naves 11 y 6) |
| Naves con mínimo < 200 MΩ | 3 de 12 | 11 de 12 |

## Lectura
- Los reactores **más antiguos (P4), que nunca han fallado, tienen menor aislamiento** que los nuevos (P3). El aislamiento baja con el tiempo y el ambiente (amoníaco, polvo, humedad). **La medición no respalda un defecto del lote 25134.**
- **La falla del 21 nov no tiene relación con el aislamiento:** fue una conexión floja.
- **Atención en P4:** la nave 11 tiene las tres bobinas por debajo de 100 MΩ, y las naves 5, 6, 7 y 12 están en el límite. Hay que limpiar y volver a medir. Si la nave 11 sigue por debajo de 100 MΩ, se le da servicio o se considera reemplazarla, según TCI.
- **Recomendación:** dejar estas lecturas como línea base y medir el aislamiento con frecuencia fija dentro del mantenimiento preventivo, anotando la temperatura y la humedad.
- **Con TCI:** no conviene enviar estas mediciones como evidencia de un defecto del lote. Sí podrían justificar el RMA de unidades puntuales (P3 nave 12; P4 nave 11 si, después de limpiarlas, siguen bajas).
