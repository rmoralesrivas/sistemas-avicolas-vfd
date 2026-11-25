# Avícolas LV — sistema con bus DC y solar (referencia de diseño)

**Cliente:** Pedro Ferreras · **Origen:** contacto con Leandro Morales a finales de 2018 · **Estado:** operando
Granja de **6 galpones de ambiente controlado**.

## Arquitectura
- **Bus DC central** que alimenta en DC los variadores de cada galpón.
- Variadores de la caseta usados **solo como rectificadores**: 6 × H100 20 HP 220 V.
- Bancos de paneles solares sobre cada galpón, interconectados directo al bus DC. Banco original de 100 kW, ampliado después (≈50 % más, por confirmar).
- Ventilación: **M100 2 HP por motor, 20 motores por galpón** (mismo modelo para todos por economía y homogeneidad; la instalación difiere de la propuesta de julio 2018, que tiene las potencias reales de los motores).
- Cuarto de bombas: 4 × H100 10 HP y 3 × H100 7.5 HP.
- Acometida Edeeste **monofásica**; respaldo con 2 plantas de 80 kW (una operando, una de respaldo) en lugar de 2 × 200 kW del diseño tradicional. Los rectificadores arrancan la planta solo cuando el solar no alcanza.

## Resultado
Consumo medido ~65 % menor que una granja vecina idéntica con instalación tradicional.

## Por qué está en este repositorio
Sirve de contraste con Palmilla 3 para revisar en el diseño:
- **Redundancia:** un variador por motor (falla de uno = pierde un extractor, no el galpón) frente a la alimentación común por galpón.
- **Punto único de falla en el bus DC y en los rectificadores:** ¿qué pasa si cae un rectificador de 20 HP? ¿Hay transferencia o reparto entre galpones?
- **Conexiones de potencia** en un ambiente con amoníaco: mismas lecciones de retorque, corrosión y termografía (`../../conocimiento/`).

## Pendientes
- [ ] Confirmar la ampliación del banco solar
- [ ] Documentar las protecciones del bus DC (fusibles, seccionadores, precarga)
- [ ] Historial de fallas desde 2018: qué ha fallado y cómo se detectó
- [ ] Nuevo proyecto pedido por Yanuel para Avícolas LV: alcance y diseño
