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
