<img src="media/image1.png" style="width:2.39583in;height:0.94792in" />

<img src="media/image2.png" style="width:6.5in" />

**INFORME TÉCNICO**

**Análisis de falla eléctrica**

Tablero de variadores · Nave 11, Núcleo 3

**CLIENTE** Pollo Cibao

**FECHA DEL EVENTO** 21 de noviembre de 2026

**FECHA DEL INFORME** 29 de noviembre de 2026

**PREPARADO POR** A.C.S. Dominican Republic S.R.L.

# 1. Objeto y alcance

El presente informe documenta la falla eléctrica ocurrida en la Nave 11 del Núcleo 3, las evidencias recopiladas, el mecanismo de falla más probable y las acciones propuestas para reducir el riesgo de recurrencia.

2\. Identificación del evento

3\. Diseño y configuración de la instalación

4\. Cronología del evento

5\. Inspección técnica y evidencias

6\. Análisis de causa raíz y factores contribuyentes

7\. Preguntas y observaciones del personal técnico de Pollo Cibao

8\. Alternativas de continuidad operativa  
9. Recomendaciones  
10. Conclusiones

# 2. Identificación del evento

| **Dato**                        | **Valor**                                         |
|---------------------------------|---------------------------------------------------|
| Cliente                         | Pollo Cibao                                       |
| Ubicación                       | Núcleo 3, Nave 11 (tablero de variadores)         |
| Fecha del evento                | 21 de noviembre de 2026, alarma desde las 10:16 h |
| Edad del lote                   | Día 42                                            |
| Mortalidad reportada            | 38,000 aves                                       |
| Mantenimiento de la instalación | A cargo de Pollo Cibao                            |
| Elaborado por                   | A.C.S. Dominican Republic S.R.L.                  |

# 3. Diseño y configuración de la instalación

Cada nave del Núcleo 3 dispone de un tablero de variadores alimentado a 240 V trifásicos, 60 Hz. Un interruptor principal y un reactor de línea comunes alimentan los 21 variadores. Los actuadores de las entradas de túnel también reciben alimentación desde este tablero

| **Componente**                         | **Modelo / característica**                                                          |
|----------------------------------------|--------------------------------------------------------------------------------------|
| Interruptor principal                  | Terasaki TemBreak E250-SF, 3P, 175 A, termomagnético (IEC 60947-2)                   |
| Conductor de alimentación a variadores | Cobre 35 mm²                                                                         |
| Reactor de línea (entrada)             | TCI KDRF28H, 3Ø, 75 A, 25 HP, alta impedancia, 151 W de pérdidas a corriente nominal |
| Bornera del reactor                    | Curtis Industries serie 71000, 85 A, 600 V, calibre 1–4 AWG, torque 35 lb·in         |
| Conexión cable–reactor                 | Terminal tipo pin prensado, insertado en borne de caja                               |
| Variadores                             | 21 × LS S100 (14 de 3 HP para extractores; 7 de 1 HP para comederos, bombas y silo)  |
| Reactores de salida                    | TCI serie KDR, en comederos (4) y bombas (2)                                         |
| Protección de ramas                    | Interruptores automáticos de 10, 16, 20 y 25 A, según carga                          |

| **Carga**                 | **Cant.** | **Motor**                                                               |
|---------------------------|-----------|-------------------------------------------------------------------------|
| Extractores               | 14        | Gofee EC Direct Drive GFPM 1500-650-230, 1,5 kW (2 HP), 11,2 A de placa |
| Comederos                 | 4         | 0,5 HP, 230 V 3Ø, 1,7 A                                                 |
| Bombas de paneles húmedos | 2         | Barnes SP75X, 0,75 HP, 120 V 1Ø, 9,8 A                                  |
| Silo                      | 1         | CIMA, 1,2 HP, 220 V 3Ø, 4,7 A                                           |

## 3.1 Diagrama unifilar del tablero de variadores<img src="media/image3.png" style="width:6.5in;height:4.33333in" />

|     |
|-----|

# 4. Cronología del evento

El registro del controlador SKOV abarca un intervalo de 1 h 32 min entre las 10:16 y las 11:48 h. Este intervalo corresponde a los eventos y alarmas climáticas registrados.

| **Hora**    | **Evento registrado por SKOV**                                        | **Duración** |
|-------------|-----------------------------------------------------------------------|--------------|
| 10:16       | Apertura túnel por temperatura de refrigeración del túnel 1 (34,4 °C) | 1 h 28 min   |
| 10:18       | Fallo entrada túnel 1 y 2: posición real del obturador 0 %            | 6 min        |
| 10:24       | Temperatura absoluta alta: 40,1 °C                                    | 1 h 23 min   |
| 10:24       | Se activa la apertura de emergencia simple por alarma climática       | 1 h 23 min   |
| 10:40       | Temperatura de túnel alta: 40,6 °C                                    | 1 h 4 min    |
| 11:44–11:48 | Se normalizan las alarmas de temperatura                              | —            |
| 12:21       | Fallo de bomba de refrigeración del túnel 1                           | 1 min        |
| 12:36–12:37 | Pruebas manuales de alarma                                            | 0 min        |

| <img src="media/image4.jpg" style="width:3.02083in;height:2.27083in" /> | <img src="media/image5.jpg" style="width:3.02083in;height:2.27083in" /> |
|-------------------------------------------------------------------------|-------------------------------------------------------------------------|

*Figura 2. Registro de actividad del controlador SKOV, Nave 11, 21 y 22 de noviembre de 2026.*

## 4.1 Secuencia interpretada:

1.  El borne de entrada L1 del reactor habría experimentado un calentamiento progresivo por aumento de la resistencia de contacto. Este mecanismo puede desarrollarse sin sobrecorriente; durante esta etapa la corriente de línea se mantuvo en su valor normal.

2.  El deterioro térmico y la carbonización del aislamiento provocaron una falla eléctrica. Se reportó el disparo del interruptor principal de 175 A.

3.  La apertura del interruptor común habría interrumpido la alimentación de los 14 extractores y de los actuadores de las entradas de túnel. Esto es compatible con el registro de posición del 0 % a las 10:18 h.

4.  La temperatura interior superó los 40 °C con un lote de 42 días. Los registros climáticos se normalizaron entre las 11:44 y las 11:48 h.

# 5. Inspección técnica y evidencias

El daño visible se concentra en el borne de entrada L1 del reactor y en el tramo de conductor conectado a él. El patrón es compatible con una conexión de alta resistencia y NO es típico de una sobrecarga trifásica uniforme.

## 5.1 Punto de falla

- El borne L1 de la bornera del reactor está carbonizado y la cavidad del borne quedó vacía.

- El conductor de 35 mm² presenta daño térmico cerca del borne y conserva el terminal tipo pin en su extremo.

- Los bornes y cables de las fases L2 y L3 no presentan daño.

- La ausencia de daño visible en L2 y L3 favorece la hipótesis de calentamiento localizado.

- El interruptor principal de 175 A se disparó.

| <img src="media/image6.jpg" style="width:2.5in;height:3.33333in" /> | <img src="media/image7.jpg" style="width:2.5in;height:3.33333in" /> |
|---------------------------------------------------------------------|---------------------------------------------------------------------|

*Figura 3. Conductor de 35 mm² de L1 con terminal tipo pin (izquierda) y borne L1 carbonizado (derecha).*

## 5.2 Condiciones ambientales

El terminal L1 del interruptor presenta depósitos verdosos compatibles con corrosión del cobre. La humedad y el ambiente con amoníaco de la nave pueden favorecer este deterioro y elevar la resistencia de contacto.

| <img src="media/image8.jpg" style="width:2.5in;height:3.33333in" /> | <img src="media/image9.jpg" style="width:2.5in;height:3.33333in" /> |
|---------------------------------------------------------------------|---------------------------------------------------------------------|

*Figura 4. Interruptor Terasaki E250-SF de 175 A (izquierda) y depósitos de corrosión en L1 (derecha), Nave 11.*

## 5.3 Inspección termográfica de los reactores

## Figura 5. Termografías del Núcleo 3, naves 1 a 12

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<tbody>
<tr class="odd">
<td><p><img src="media/image10.jpg" style="width:1.45833in;height:1.94792in" /></p>
<p>Nave 1</p></td>
<td><p><img src="media/image11.jpg" style="width:1.45833in;height:1.94792in" /></p>
<p>Nave 2 (1)</p></td>
<td><p><img src="media/image12.jpg" style="width:1.45833in;height:1.94792in" /></p>
<p>Nave 2 (2)</p></td>
<td><p><img src="media/image13.jpg" style="width:1.45833in;height:1.94792in" /></p>
<p>Nave 2 (3)</p></td>
</tr>
<tr class="even">
<td><p><img src="media/image14.jpg" style="width:1.45833in;height:1.94792in" /></p>
<p>Nave 3</p></td>
<td><p><img src="media/image15.jpg" style="width:1.45833in;height:1.94792in" /></p>
<p>Nave 4</p></td>
<td><p><img src="media/image16.jpg" style="width:1.45833in;height:1.94792in" /></p>
<p>Nave 5</p></td>
<td><p><img src="media/image17.jpg" style="width:1.45833in;height:1.94792in" /></p>
<p>Nave 6</p></td>
</tr>
<tr class="odd">
<td><p><img src="media/image18.jpg" style="width:1.45833in;height:1.94792in" /></p>
<p>Nave 7 (1)</p></td>
<td><p><img src="media/image19.jpg" style="width:1.45833in;height:1.94792in" /></p>
<p>Nave 7 (2)</p></td>
<td><p><img src="media/image20.jpg" style="width:1.45833in;height:1.94792in" /></p>
<p>Nave 7 (3)</p></td>
<td><p><img src="media/image21.jpg" style="width:1.45833in;height:1.94792in" /></p>
<p>Nave 8 (1)</p></td>
</tr>
<tr class="even">
<td><p><img src="media/image22.jpg" style="width:1.45833in;height:1.94792in" /></p>
<p>Nave 8 (2)</p></td>
<td><p><img src="media/image23.jpg" style="width:1.45833in;height:1.94792in" /></p>
<p>Nave 9 (1)</p></td>
<td><p><img src="media/image24.jpg" style="width:1.45833in;height:1.94792in" /></p>
<p>Nave 9 (2)</p></td>
<td><p><img src="media/image25.jpg" style="width:1.45833in;height:1.94792in" /></p>
<p>Nave 10 (1)</p></td>
</tr>
<tr class="odd">
<td><p><img src="media/image26.jpg" style="width:1.45833in;height:1.94792in" /></p>
<p>Nave 10 (2)</p></td>
<td><p><img src="media/image27.jpg" style="width:1.45833in;height:1.94792in" /></p>
<p>Nave 10 (3)</p></td>
<td><p><img src="media/image28.jpg" style="width:1.45833in;height:1.94792in" /></p>
<p>Nave 11 (1)</p></td>
<td><p><img src="media/image29.jpg" style="width:1.45833in;height:1.94792in" /></p>
<p>Nave 11 (2)</p></td>
</tr>
<tr class="even">
<td><p><img src="media/image30.jpg" style="width:1.45833in;height:1.94792in" /></p>
<p>Nave 11 (3)</p></td>
<td><p><img src="media/image31.jpg" style="width:1.45833in;height:1.94792in" /></p>
<p>Nave 12 (1)</p></td>
<td><p><img src="media/image32.jpg" style="width:1.45833in;height:1.94792in" /></p>
<p>Nave 12 (2)</p></td>
<td><p><img src="media/image33.jpg" style="width:1.45833in;height:1.94792in" /></p>
<p>Nave 12 (3)</p></td>
</tr>
</tbody>
</table>

## 5.4 Verificación del apriete de conexiones

En presencia del personal de Pollo Cibao se reapretaron los puntos de conexión del Núcleo 3. Se encontraron conexiones flojas en algunas naves, en otras estaban bien apretadas, varias de las conexiones flojas no mostraban puntos calientes visibles en ese momento. La termografía debe complementarse con inspección y verificación ya que una conexión floja puede no calentarse hasta que la carga sube.

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>Atención</p>
<p>En las naves 9 y 12 se reportaron conductores cercanos a 90 °C. Identificar los componentes y verificar los mismos; véase la sección 9,1.</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

# 6. Análisis de causa raíz y factores contribuyentes

La hipótesis principal es el aumento progresivo de la resistencia de contacto en el borne de entrada L1 del reactor de la Nave 11. La evidencia física respalda este mecanismo, varias condiciones de operación aceleraron ese aumento, la corriente de la carga fue normal durante el proceso.

## 6.1 Mecanismo de falla

Una resistencia de contacto R disipa potencia por efecto Joule (P = I² × R). Para una corriente de referencia de 61 A, medida durante la inspección posterior, se obtienen los siguientes valores ilustrativos:

| **Resistencia de contacto** | **Potencia en el borne** | **Condición ilustrativa**     |
|-----------------------------|--------------------------|-------------------------------|
| 0,1 mΩ                      | 0,4 W                    | Conexion sana y apretada      |
| 1 mΩ                        | 3,7 W                    | Conexion floja u oxidada      |
| 5 mΩ                        | 18,6 W                   | Calentamiento severo          |
| 10 mΩ                       | 37,2 W                   | Carbonizacion del aislamiento |

El calentamiento puede acelerar la oxidación y degradar la conexión, incrementando nuevamente la resistencia. La carbonización del aislamiento puede favorecer arcos o fallas entre conductores o hacia tierra, capaces de provocar el disparo de la protección.

## 6.2 Factores que pudieron acelerar el deterioro

1.  **Ciclos térmicos diarios. La demanda de ventilación varía entre el día y la noche. La expansión y contracción térmicas pueden favorecer la pérdida de presión de contacto. Durante la inspección conjunta se encontraron conexiones flojas en varias naves.**

2.  **Ambiente húmedo y con amoníaco. La corrosión observada en el interruptor evidencia deterioro de las conexiones expuestas; su contribución al daño de L1 debe evaluarse.**

3.  **Tipo de conexión. El cable de 35 mm2 se conectó al borne de caja mediante un terminal tipo pin prensado, método aceptado para este tipo de borne. Como toda conexión atornillada sometida a calor y ciclos térmicos, requiere verificación periódica del apriete.**

4.  **Mantenimiento preventivo y predictivo. No sabemos si existe un programa periódico de termografía y reapriete del tablero.**

## 6.3 Lo que no causo la falla

- **Sobrecarga del conductor.** La demanda máxima medida (61 A con todas las cargas al 100 % excepto el silo) es aproximadamente la mitad de la capacidad del conductor de 35 mm². El daño en una sola fase y en un solo punto descarta la sobrecarga.

- **Tamaño del interruptor principal.** Ningún interruptor termomagnético detecta una conexión de alta resistencia, porque la corriente de línea no aumenta

## 6.4 Tiempo de desarrollo y antecedentes comparativos

El tiempo que tarda una conexión en deteriorarse depende de las condiciones a las que está sometida, no solo de su tiempo en servicio.

Las termografías del Núcleo 3 muestran máximos de imagen de aproximadamente 73–96 °C. Estos valores no equivalen necesariamente a la temperatura de la bornera ni acreditan una exposición continua. Los ciclos de carga y el ambiente pueden contribuir a la relajación de las conexiones.

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>Comparación con el Núcleo 4 y la Granja Acacia</p>
<p>El Núcleo 4 tiene el mismo tablero, el mismo reactor, el mismo tipo de terminal y el mismo método de instalación. Opera desde el 28 de marzo de 2025, unos 20 meses, sin una falla de este tipo.</p>
<p>Granja Acacia tiene el mismo tablero, el mismo tipo de reactor, el mismo tipo de terminal y el mismo método de instalación. Opera desde el 28 de marzo de 2021, sin una falla de este tipo.</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

# 7. Preguntas y observaciones del personal técnico de Pollo Cibao

1.  ¿Por qué se seleccionó un interruptor principal de 175 A? ¿Pudo su calibre permitir el daño del conductor antes del disparo?

2.  ¿Por qué se seleccionó un reactor de 75 A y cómo se evalúan su corriente y temperatura de operación?

3.  ¿Por qué el sistema no dispone de un respaldo que mantenga una ventilación mínima ante una falla?

## 7.1 Observación 1: interruptor principal de 175 A

El interruptor de 175 A sí actuó: disparó y despejó la falla. Un interruptor de 125 A, o de menos capacidad, no habría detectado el calentamiento del borne, y el resultado del 21 de noviembre habría sido el mismo.

### 7.1.1 Porque ningún tamaño de interruptor habría evitado el calentamiento

El interruptor termomagnético responde principalmente a la corriente y al calentamiento de su propio elemento térmico, no a la temperatura de un borne remoto

| **Condición**                             | **Corriente**     | **125 A: actuación esperada**                    | **175 A: actuación esperada**                    |
|-------------------------------------------|-------------------|--------------------------------------------------|--------------------------------------------------|
| Todas las cargas al 100 % (medido)        | 61 A              | No                                               | No                                               |
| Con el silo encendido (estimado)          | 66 A              | No                                               | No                                               |
| Pérdida de fase (escenario teórico)       | ~110 A, no medido | No previsible por sobrecorriente en este ejemplo | No previsible por sobrecorriente en este ejemplo |
| Cortocircuito por aislamiento carbonizado | Varios Ka         | Si, magnético                                    | Si, magnético                                    |

. Durante todo el calentamiento del borne la corriente se mantuvo por debajo del umbral de cualquiera de los dos interruptores. Ambos habrían disparado solo al producirse el cortocircuito final, y en ese momento los extractores se habrían detenido de igual manera.

### 7.1.2 Protección del alimentador de motores

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p><strong>Criterio normativo: NEC 240.4(G) y Artículo 430, Parte V</strong></p>
<p>En un alimentador de motores, el interruptor principal protege contra <strong>cortocircuito y falla a tierra</strong>. La protección contra <strong>sobrecarga</strong> de cada motor la realiza su variador, mediante la protección térmica electrónica del LS S100.</p>
<p>Por eso la norma (NEC 240.4(G) y 430.62) <strong>permite que el interruptor de un alimentador de motores sea mayor que la capacidad del conductor</strong>. El conductor queda protegido contra sobrecarga por los variadores y contra cortocircuito por el interruptor principal.</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

El conductor de 35mm2 está protegido en las dos condiciones que le aplican:

- **Cortocircuito:** **durante un cortocircuito, un cable de cobre de 35 mm² soporta sin dañarse una energía de hasta unos 16 millones de A²s (k²S² = 115² × 35²). El interruptor E250-SF abre un cortocircuito en menos de 1/60 de segundo, y la energía que deja pasar en ese tiempo es muy inferior a ese límite**

- **Sobrecarga:** **las cargas conectadas no pueden sobrecargar el conductor. Los extractores trabajan sobre su curva de ventilador y cada variador limita su corriente de salida. La demanda máxima medida (61 A, unos 66 A con el silo) es aproximadamente la mitad de la capacidad del conductor (115–130 A según el aislamiento).**

- 

### 7.1.3 Criterio de selección: 175 A en lugar de 125 A

El diseño original contemplaba 125 A. Según el criterio de diseño de A.C.S., se seleccionaron 175 A para reducir el riesgo de disparos intempestivos por las siguientes razones:

1.  **Corriente de arranque al energizar. Cuando regresa la energía o el transfer cambia entre red y planta, los 21 variadores se encienden al mismo tiempo y cargan sus condensadores internos. Durante unos milisegundos toman una corriente varias veces mayor que la normal. El disparo instantáneo de un interruptor es proporcional a su tamaño: uno de 125 A dispara con una corriente menor que uno de 175 A, y por eso tiene más probabilidad de disparar en ese momento sin que exista una falla.**

2.  **Forma de la corriente de los variadores. Los variadores no toman la corriente de forma continua y suave, sino en pulsos. Esos pulsos tienen valores pico más altos que los de una carga común de la misma potencia, y el interruptor los recibe. El reactor de línea los reduce, pero no los elimina.**

3.  **Un disparo en falso tiene el mismo efecto que una falla. Un disparo del interruptor principal detiene los 14 extractores. Evitar disparos sin falla real es una medida directa de protección de las aves.**

### 7.1.4 Respuesta a la observación 1

**El tamaño del interruptor no fue causa de la falla ni habría podido evitarla. Lo que sí habría evitado la mortalidad es detectar a tiempo la conexión defectuosa (reapriete y termografía periódicos) y responder a la alarma**.

## 7.2 Observación 2: reactor de línea de 75 A

La corriente medida, aproximadamente 61 A, representa el 81 % de los 75 A nominales. La estimación original con el silo es de aproximadamente 66 A (88 %), pendiente de medición.

### 7.2.1 Criterio de selección y mediciones

El criterio de diseño fue la demanda simultánea de la nave. La corriente de placa del motor del extractor (11,2 A) no equivale necesariamente a la corriente de entrada de su variador.

Durante la prueba posterior, con 14 extractores, 4 comederos y 2 bombas operando al 100 % según lo reportado, se registraron aproximadamente 61 A.

No corresponde sumar directamente corrientes de placa de motores, número de fases y variadores. El dimensionamiento debe considerar las corrientes de entrada de los variadores, simultaneidad y condiciones nominales aplicables.

La medición se realizó en presencia del personal de Pollo Cibao con una pinza Fluke 377 FC de verdadero valor eficaz (True RMS), dentro de las limitaciones del instrumento. El silo no se pudo activar porque las tolvas estaban llenas. Se documentaron dos lecturas.

| **Condición**                                                        | **Corriente** | **% de 75 A** |
|----------------------------------------------------------------------|---------------|---------------|
| Todas las cargas al 100 %, sin silo (medido)                         | 61 A          | 81 %          |
| Con silo (estimación orientativa basada en 4,7 A de placa del motor) | ~66 A         | 88 %          |

| <img src="media/image34.jpg" style="width:2.5in;height:3.33333in" /> | <img src="media/image35.jpg" style="width:2.5in;height:3.33333in" /> |
|----------------------------------------------------------------------|----------------------------------------------------------------------|

*Figura 6. Medición posterior con pinza Fluke 377 FC en el alimentador de la Nave 11, sin el silo: 61,1 A y 60,6 A.*

### 7.2.2 Temperatura de operación

El reactor de línea genera pérdidas térmicas durante su funcionamiento. Según los datos consignados, el KDRF28H disipa 151 W a corriente nominal y pesa aproximadamente 14 kg.

Según su placa de datos, el fabricante (TCI) lo específica para un **ambiente máximo de 40 °C y un aumento de temperatura máximo de 135 °C**; es decir, admite en el devanado unos 175 °C. Las temperaturas de superficie medidas equivalen a un aumento de 40 a 62 °C sobre el ambiente, menos de la mitad del límite del fabricante.

| **Parámetro**                         | **Medido (Núcleo 3)** | **Límite del fabricante** |
|---------------------------------------|-----------------------|---------------------------|
| Temperatura ambiente                  | 30–36 °C              | 40 °C máx.                |
| Temperatura de superficie del reactor | 73–96 °C              | ≈175 °C en devanado       |
| Elevación de temperatura              | 40-62 °C              | 135 °C (max)              |

Como en todo equipo que opera con temperatura, se recomienda verificar periódicamente el apriete de sus conexiones.

## 7.3 Observación 3: respaldo de ventilación mínima

El sistema dispone de una alarma climática SKOV con sirena y señal luminosa exterior, destinada a alertar al personal. Esta función de aviso no constituye un respaldo eléctrico de la ventilación.

El registro del 21 de noviembre abarca 1 h 32 min de eventos climáticos.

Como todo diseño eléctrico a mayor prevención de fallas mayor la inversión, si queremos mayor protección antes este tipo de fallas hay varias opciones para evaluar

# 8. Alternativas de continuidad operativa

8.1 Sectorización del tablero. Dividir la alimentación en dos, tres o cuatro grupos independientes, cada uno con interruptor y reactor propios, reduciría el impacto de una falla localizada. No elimina las fallas comunes aguas arriba, como la interrupción del alimentador de la nave.

8.2 Respaldo mediante baterías e inversor. Evaluar un sistema por nave capaz de alimentar inicialmente el 50 % de los extractores, las bombas de los paneles evaporativos y los actuadores necesarios.

La autonomía de una, dos, tres o más horas y la posibilidad de respaldar el 100 % deben definirse mediante cálculo térmico, potencia, energía, compatibilidad trifásica, transferencia y segregación del circuito averiado. El 50 % es una propuesta inicial, no una garantía de ventilación suficiente.

# 9. Recomendaciones

Se observaron condiciones térmicas y conexiones que requieren atención prioritaria en el Núcleo 3, especialmente en las naves 9 y 12. Las intervenciones deben coordinarse con ventilación alternativa segura y personal eléctrico calificado.

## 9.1 Acciones inmediatas (0–7 días)

1.  **Naves 9 y 12: inspeccionar de inmediato los conductores y bornes señalados. Desenergizar, bloquear y verificar ausencia de tensión antes de intervenir; sustituir componentes dañados.**

2.  **Inspección de todas las naves del Núcleo 3:** revisar las borneras de reactor por decoloración, plástico deformado u óxido, y reemplazar cualquier borne, cable o terminal con signos de calentamiento.

3.  **Reapriete de conexiones: bornera del reactor al torque indicado por el fabricante (35 lb·in, 4.0 N·m, según la etiqueta Curtis 71000) y terminales del interruptor según Terasaki para el E250-SF. Dejar registro firmado por nave**

4.  **Protocolo de respuesta: definir atención inmediata, responsables por turno, escalamiento, verificación de sirena y señal luminosa, disponibilidad de repuestos en sitio y sus herramientas para atender este tipo de emergencia.**

5.  **Termografía en hora de máxima demanda: repetir las mediciones entre las 12:00 y las 15:00 h, registrando corriente por fase, temperatura ambiente y componente medido, sin exponer al personal a riesgos eléctricos.**

## 9.2 Acciones a corto plazo (30 días)

1.  **Mantenimiento preventivo de evaluación: inspección detallada de todas las conexiones de potencia de los tableros del Núcleo 3 y 4 (bornera del reactor, terminales del interruptor cables y barra de distribución), con termografía bajo carga y medición de corriente, tensión y distorsión por fase.**

2.  **Programa de mantenimiento: establecer termografía mensual y revisión de conexiones en cada lote, con intervención de apriete únicamente conforme al procedimiento del fabricante y registro por nave.**

# 10. Conclusiones

1.  La evidencia física respalda como mecanismo más probable una conexión de alta resistencia en el borne L1 del reactor. Los ciclos térmicos, el ambiente corrosivo y la pérdida de presión de contacto son posibles factores contribuyentes.

2.  El interruptor de 175 A disparó y despejó la falla. Su tamaño no causó el evento: ningún interruptor termomagnético, tampoco uno de 125 A o menor, detecta una conexión defectuosa con la corriente normal de la carga.

3.  El reactor de 75 A opera dentro de su capacidad nominal (81–88 %). Su temperatura de operación está dentro del rango, las conexiones requieren verificación periódica.

4.  La pérdida de ventilación y las temperaturas superiores a 40 °C son compatibles con un episodio de estrés térmico asociado a la mortalidad reportada de 38.000 aves. El intervalo de alarmas fue de 1 h 32 min.

5.  Las condiciones observadas en otras naves justifican acciones prioritarias, especialmente en las naves 9 y 12, así como la evaluación de alternativas de continuidad operativa.

<table>
<colgroup>
<col style="width: 46%" />
<col style="width: 6%" />
<col style="width: 46%" />
</colgroup>
<thead>
<tr class="header">
<th><p><strong>Elaborado por</strong></p>
<p>A.C.S. Dominican Republic S.R.L.</p></th>
<th></th>
<th><p><strong>Recibido por</strong></p>
<p>Pollo Cibao</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>
