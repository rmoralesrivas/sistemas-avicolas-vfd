# Sistemas avícolas con variadores — base de conocimiento

Repositorio interno de Ricardo Morales (Tecnodom) para **prever problemas** en sistemas de ventilación y bombeo avícola con variadores de frecuencia, reactores de línea y energía solar, y así **diseñar mejor los próximos sistemas y corregir los que ya están operando**.

> Privado. Contiene evidencia de casos reales de clientes.

## Estructura
```
casos/                      Un folder por proyecto o incidente
  2026-11_pollo-cibao_palmilla-3/   Falla por falso contacto, galpón 11
  pollo-cibao_palmilla-4/           Mismo diseño que Palmilla 3, sano (caso de control)
  avicolas-lv/                      Granja con bus DC + solar (referencia de diseño)
conocimiento/               Lo que aprendemos, independiente del caso
  modos-de-falla.md         Catálogo de fallas: causa, detección, prevención
  termografia.md            Cómo medir e interpretar
  ambiente-avicola.md       Amoníaco, polvo, humedad, calor
  reactores.md              Dimensionamiento, conexión y verificación de reactores
checklists/                 Listas para usar en campo
  diseno.md
  puesta-en-marcha.md
  mantenimiento.md
plantillas/
  caso.md                   Formato para documentar un caso nuevo
```

## Cómo usarlo
1. Cada incidente o proyecto nuevo → copiar `plantillas/caso.md` a `casos/AAAA-MM_cliente_proyecto/`.
2. Lo que se aprenda y aplique a otros sistemas → pasarlo a `conocimiento/` y, si es accionable, a un checklist.
3. Antes de diseñar o entregar un sistema → recorrer `checklists/diseno.md` y `checklists/puesta-en-marcha.md`.

## Casos
| Caso | Tipo | Estado |
|---|---|---|
| [Pollo Cibao — Palmilla 3](casos/2026-11_pollo-cibao_palmilla-3/informe-interno.md) | Incidente: falso contacto en reactor, mortandad ~40,000 pollos | En investigación |
| [Pollo Cibao — Palmilla 4](casos/pollo-cibao_palmilla-4/README.md) | Referencia sana: mismo diseño, 2+ años sin fallas | Operando |
| [Avícolas LV](casos/avicolas-lv/README.md) | Referencia de diseño: bus DC + solar, desde 2018 | Operando |
