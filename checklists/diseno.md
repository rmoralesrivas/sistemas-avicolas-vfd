# Checklist de diseño — sistemas avícolas con variadores

## Redundancia y continuidad
- [ ] ¿La falla de un solo componente (breaker, reactor, conductor, variador) puede detener toda la ventilación del galpón? Si sí, dividir en grupos.
- [ ] Respaldo de energía (planta) y tiempo de transferencia
- [ ] Cortinas de emergencia / ventilación natural de respaldo (coordinar con la granja)
- [ ] Señal de falla del variador y de pérdida de fase hacia el controlador de clima o un sistema de alarma

## Potencia
- [ ] Reactor dimensionado por la corriente real **al ~80 % de su máximo**; considerar dos reactores por galpón
- [ ] Breaker coordinado con el elemento más débil (reactor, regleta, conductor)
- [ ] Calibre del conductor **dentro del rango de la regleta**; si no, tramo de transición o reactor con terminal de ojo
- [ ] Terminales compatibles con el calibre del conductor según el fabricante (evitar puntera en conductor grueso si el borne no la admite)
- [ ] Regletas y bornes fuera de fuentes de calor
- [ ] Protección por falla/desbalance de fase en el tablero general
- [ ] Analizador de red antes del diseño si la acometida tiene historial de eventos

## Ambiente
- [ ] Grado de protección del tablero, filtros, ventilación y ubicación
- [ ] Terminales estañados y antioxidante

## Entregables al cliente
- [ ] Plan de mantenimiento por escrito (retorque, termografía, limpieza) **firmado de recibido**
- [ ] Responsable de la respuesta a alarmas definido por la granja
