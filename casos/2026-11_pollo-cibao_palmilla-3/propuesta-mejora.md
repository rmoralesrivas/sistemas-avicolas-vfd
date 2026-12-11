# Propuesta de mejora — Palmilla 3 (dic 2026)

Contexto: reunión de Lucas Noriega con la directiva y con mantenimiento de Pollo Cibao (8 dic 2026). Objetivo: que la nave pueda reaccionar mejor ante una falla del tablero sin rediseñarlo por completo.

## Opción elegida para Palmilla 3: bypass del reactor con conmutador 0-I-II

```
Acometida 240 V 3Ø
      │
Breaker principal 175 A (Terasaki E250-SF) ── contacto AL de disparo → SKOV
      │
      ├── Polo de ENTRADA (cerrado en I) ── Reactor KDRF28H ── Polo de SALIDA (cerrado en I) ──┐
      │                                                                                         ├── Bus de variadores
      └── Polo de BYPASS (cerrado en II) ───────────────────────────────────────────────────────┘
```
Los tres polos son **un solo conmutador de levas 0-I-II** (6–9 polos, 240 V, ≥100 A; AC-23 si se maniobra con carga).

- **Posición I (normal):** breaker → reactor → bus.
- **Posición 0:** todo abierto.
- **Posición II (bypass):** breaker → bus directo. **El reactor queda aislado por los dos lados** (entrada y salida).

### Por qué aislar los dos lados
Si solo se abriera la entrada, en el bypass el bus energizaría el reactor por la salida. Si la falla está en sus bornes (como el 21 nov), el breaker vuelve a disparar, y además el reactor no se puede reparar con seguridad.

### Procedimiento para el personal de la granja (etiqueta en la puerta del tablero)
1. Alarma de disparo → abrir el breaker principal.
2. Girar el conmutador a la posición II.
3. Cerrar el breaker. La ventilación se restablece en 1–2 minutos.
4. **Si vuelve a disparar, la falla no está en el reactor** (está en el bus o en un variador) → dejar así y llamar al electricista.

### Ventajas
- Menor costo que un segundo reactor con breaker y enclavamiento.
- Cabe en el tablero actual.
- Cubre el punto que falló (el reactor y sus bornes).

### Limitaciones
- Sin reactor aumentan los armónicos y la corriente de arranque: aceptable por horas o días mientras se repara, no como operación permanente.
- Depende de que alguien llegue a operarlo → **el contacto AL del breaker al SKOV es parte esencial de la propuesta**.
- No cubre fallas del breaker principal ni del bus.

### Trabajos complementarios
- Rehacer las conexiones del reactor con terminales compatibles con la bornera Curtis 71000 (eliminar el cable de 35 mm² forzado).
- Confirmar de dónde se alimenta la presión estática (actuadores de las entradas de túnel). Si sale de este tablero, pasarla a un circuito independiente con respaldo.

## Alternativa evaluada: breaker y reactor de respaldo (idea de Lucas / Raúl Guerrero)
Solo funciona como camino apagado con enclavamiento mecánico y aislamiento a la salida del reactor. En paralelo permanente no sirve: los reactores se reparten mal la corriente (±10 % de tolerancia) y un cortocircuito dispara los dos caminos. Además requiere un segundo reactor y un segundo breaker. **Se descartó a favor del bypass.**

## Diseño para proyectos nuevos: tres grupos por nave
```
Breaker principal ── Bus ──┬── Breaker ≈50 A ── Reactor ≈45 A ── Extractores 1–7   (≈27–32 A)
                           ├── Breaker ≈50 A ── Reactor ≈45 A ── Extractores 8–14  (≈27–32 A)
                           └── Breaker ≈30 A ── Reactor ≈25 A ── Comederos, bombas, silo (≈8–12 A)
```
- Si falla A o B, quedan 7 extractores funcionando sin intervención; si falla C, siguen los 14 extractores.
- Los reactores trabajan al 60–70 % (con margen) y el cable de 16 mm² queda dentro del rango de la bornera.
- **Pendiente:** selectividad entre los breakers de grupo y el principal (tablas de Terasaki o breakers limitadores de corriente), y los modelos exactos de TCI.

## Actualización 9 dic 2026: bypass con tres breakers y papel del main de 175 A

### Esquema
Los seccionadores se sustituyen por **tres breakers de 125 A, 3 polos**, de marca reconocida (preferiblemente Terasaki, igual que el main):
- **A:** entrada del reactor.
- **B:** salida del reactor.
- **C:** bypass directo al bus.

Normal: A y B cerrados, C abierto. Falla del reactor: abrir A y B, cerrar C. Si se cierra C con A y B cerrados, el bypass solo queda en paralelo con el reactor. No es un cortocircuito, así que el enclavamiento mecánico es opcional.

Cotizaciones y proveedores: repositorio `proveedores-rd`.

### Argumento: el main de 175 A se mantiene
El main de 175 A **no se toca y sigue siendo el principal del tablero**. Los breakers de 125 A **no lo cuestionan, lo complementan**:
1. **Son dos niveles con funciones distintas.** El main protege la acometida y el tablero completo, y es el seccionamiento general. Los de 125 A son dispositivos de maniobra del bypass y protección local de cada camino.
2. **Selectividad.** Con 125 A aguas abajo y 175 A aguas arriba, una falla en el camino del reactor (como la del 21 nov) dispara primero el breaker local. El main queda cerrado y el operador solo tiene que pasar a C. Con un main ajustado a la carga no habría margen para escalonar los dos niveles.
3. **El main conserva su holgura** para el arranque simultáneo de los ventiladores después de un corte, para variaciones de la red y para ampliaciones. Esos son los argumentos de dimensionamiento que presenta ACS.
4. **Resultado:** el reactor y sus conexiones quedan protegidos a 125 A, más cerca de su corriente real, sin perder la robustez del main.

### Nota interna (no para el cliente)
Revisar el calibre de los tramos que quedan solo bajo el main de 175 A (del main a los breakers A y C). Deben ser cortos y de un calibre acorde a 175 A, o el argumento de "protección por niveles" queda incompleto.

## Actualización 10 dic 2026: rev. B, dos principales de 175 A enclavados
ACS (Lucas y Yanuel) pide no presentar breakers por debajo de 175 A, porque llevan dos años defendiendo ese criterio ante el cliente.

Se elimina el principal único Q0 y queda este esquema:
- **Q1:** el E250-SF de 175 A existente, ahora principal de la rama del reactor.
- **Q3:** E250-SF de 175 A nuevo, principal del bypass, con enclavamiento mecánico respecto de Q1.
- **Q2:** E250-SF de 175 A nuevo, para aislar la salida del reactor.
- Contactos AL de Q1 y Q3 cableados en paralelo hacia el SKOV.

Por nave son 2 breakers nuevos en lugar de 3. Ya no hay argumento de selectividad: cada camino tiene su propio principal de 175 A.

Pendiente: verificar la protección del alimentador aguas arriba y que Terasaki tenga enclavamiento para el E250.

Plano: `planos/PC-P3-E-01_Unifilar_Bypass_RevB.pdf`.

### Cargas auxiliares (confirmado el 10 dic 2026)
El tablero de cada galpón también alimenta las cargas auxiliares:
- el winche de presión estática (actuadores de las entradas de túnel);
- el controlador SKOV;
- la iluminación interior (luz blanca y luz azul) y la exterior;
- los tomacorrientes y la luz del cuarto eléctrico.

En la rev. B se dibujan colgando de la barra principal, después de Q2/Q3, para que operen tanto en modo normal como en bypass. Hay que verificar en sitio dónde están conectadas hoy; si están antes del reactor, se reubican a la barra.

El SKOV necesita respaldo de batería para señalizar la alarma con el tablero desenergizado.
