# Notas internas del plano PC-P3-E-02 rev. A: tres reactores con bypass (no van en el plano del cliente)

- **Esquema:** Q0 (E250-SF 175 A, existente) como principal y barra de distribución. Cada grupo n tiene:
  - Qn1: entrada del reactor, normalmente cerrado.
  - LRn: reactor.
  - Qn2: salida del reactor, normalmente cerrado.
  - Qn3: bypass, normalmente abierto, con enclavamiento mecánico respecto de Qn1.
- **Grupos:**
  - G1: extractores 1 a 7, con KDRD22H (47 A) y breakers de 50 A.
  - G2: extractores 8 a 14, igual que G1.
  - G3: comederos, bombas, silo y cargas auxiliares (winche de presión estática, SKOV, iluminación interior y exterior, tomas y luz del cuarto eléctrico), con KDRB26H (26 A) y breakers de 40 A.
- **Pendiente:** las capacidades son preliminares y quedan sujetas al levantamiento conjunto acordado en la minuta del 9/12/2026. En particular hay que medir la corriente real de G3 con las cargas auxiliares, porque puede requerir un reactor mayor que el KDRB26H.
- **Breakers:** son 9 por nave (3 por grupo) más el principal existente. Los de grupo, de 40–50 A, son selectivos con el principal de 175 A.
- **Alarma:** contactos AL de Q0, Q11, Q13, Q21, Q23, Q31 y Q33 en paralelo hacia el SKOV, que tiene batería.
- **Ventilación parcial:** con un grupo fuera, quedan 7 de 14 extractores. La minuta advierte que en la etapa final puede no alcanzar, y el bypass por grupo resuelve ese punto.
- **Verificar:** espacio en el tablero (3 reactores + 9 breakers), enclavamiento Terasaki para la serie de 40–50 A y terminales compatibles con los bornes.
