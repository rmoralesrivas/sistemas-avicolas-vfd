# Resistencia de aislamiento de los reactores KDRF28H, Palmilla 3 (12 dic 2026)

Fuente: WhatsApp de Yanuel Tineo. Cada bobina trae dos lecturas "X – Y". Se interpreta que los valores menores de 10 están en GΩ y los mayores de 50 en MΩ, y que 5.50 es el tope de escala del instrumento (más de 5.5 GΩ). **Hay que confirmar unidades, tensión aplicada y si se desconectaron todos los cables.**

Criterio de TCI (guía *Reactor DC Insulation Resistance Test*, rev. 20201124): 500 VDC durante 10 s como máximo, cada fase a tierra, con todos los cables retirados. Las tres fases deben estar balanceadas y por encima de 100 MΩ. Por debajo de 100 MΩ se da servicio o se considera reemplazo; por debajo de 25 MΩ se reemplaza de inmediato.

| Nave | Bobina 1 | Bobina 2 | Bobina 3 | Mínimo | Resultado |
|---|---|---|---|---|---|
| 1 | 5.11 / 4.20 GΩ | 3.86 / 4.23 GΩ | 4.50 / 4.30 GΩ | 3.86 GΩ | OK |
| 2 | 3.10 / 4.50 GΩ | >5.5 / >5.5 GΩ | >5.5 / >5.5 GΩ | 3.10 GΩ | OK |
| 3 | 200 / 220 MΩ | 215 / 202 MΩ | 195 / 240 MΩ | 195 MΩ | OK (bajo frente a otras naves) |
| 4 | >5.5 / >5.5 GΩ | >5.5 / >5.5 GΩ | >5.5 / >5.5 GΩ | >5.5 GΩ | OK |
| 5 | 280 / 180 MΩ | 180 / 166 MΩ | 166 / 177 MΩ | 166 MΩ | OK (el más bajo de los aceptables) |
| 6 | 5.20 / 3.40 GΩ | 3.20 / 5.30 GΩ | 4.83 / 4.80 GΩ | 3.20 GΩ | OK |
| 7 | 264 / 252 MΩ | 220 / 218 MΩ | 240 / 246 MΩ | 218 MΩ | OK |
| 8 | 4.00 / 2.20 GΩ | 1.80 / 2.40 GΩ | 3.80 / 2.60 GΩ | 1.80 GΩ | OK |
| 9 | 349 MΩ / >5.5 GΩ | 516 MΩ / >5.5 GΩ | >5.5 / >5.5 GΩ | 349 MΩ | OK, desbalanceado |
| 10 | 1.67 GΩ / 320 MΩ | 923 / 899 MΩ | >5.5 / >5.5 GΩ | 320 MΩ | OK, desbalanceado |
| 11 | 501 MΩ / 1.83 GΩ | 1.33 / 2.21 GΩ | 2.20 / 1.80 GΩ | 501 MΩ | OK |
| 12 | 301 MΩ | **73 MΩ** | 171 MΩ | **73 MΩ** | **Debajo de 100 MΩ, desbalanceado** |

## Lectura
- **11 de 12 reactores cumplen el criterio de TCI.** Esto no respalda un defecto general de aislamiento en el lote.
- **Nave 12, bobina 2: 73 MΩ.** Está en la zona de "servicio o considerar reemplazo" y desbalanceada frente a las otras dos bobinas. Antes de concluir hay que limpiarla (polvo y amoníaco hacen que la corriente fugue por la superficie) y volver a medir.
- **Naves 3, 5, 7 y 12:** sus lecturas son de cientos de MΩ, frente a GΩ en las demás. Pueden tener más contaminación o humedad.
- **Desbalance dentro de la misma bobina** (naves 9 y 10): conviene repetir la prueba con el procedimiento completo.
- Esta prueba solo evalúa el aislamiento. No detecta conexiones flojas ni cambios de inductancia; para eso está la prueba de reactancia (unos 6.1 V por bobina a 72 A).
