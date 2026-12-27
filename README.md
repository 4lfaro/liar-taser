# Liar Taser v2.0 ("Taser Bars" — Firmware MicroPython + PCB CNC Carvera Air)

> [!CAUTION]
> **ADVERTENCIA DE SEGURIDAD ELÉCTRICA / ALTO VOLTAJE**
> Este repositorio contiene el firmware y el diseño electrónico de un dispositivo experimental de entretenimiento inspirado en la mecánica de ruleta rusa de *Liar's Bar*, que conmuta un relé aislado (`K1`) hacia una etapa externa con transformador `110V–24V`. **Los circuitos de descarga eléctrica o alto voltaje pueden causar lesiones graves o interferir con dispositivos médicos (marcapasos, desfibriladores, etc.).**
> - Nunca utilices este dispositivo con personas con afecciones cardíacas, embarazadas o sin consentimiento informado.
> - Mantén estrictamente separada la zona de contactos del relé (`J_RELAY`: `COM`/`NO`/`NC`) y el transformador externo respecto al chasis lógico y la interfaz de usuario.
> - Realiza siempre las pruebas iniciales siguiendo el procedimiento de puesta en marcha segura (primero solo USB, después batería + Step-Up sin transformador usando el LED rojo `D3` y el *click* de `K1`).
> - El uso de este código y cualquier hardware asociado es bajo exclusiva responsabilidad del usuario.

Sistema completo (**firmware en MicroPython + PCB en KiCad 10 optimizada para fresado CNC en Makera Carvera Air**) para **Taser Bars**, un juego multijugador de 2 a 8 jugadores basado en **Raspberry Pi Pico (RP2040)** con pantalla **OLED SSD1306 (128×64 I2C)**, sprites monocromáticos `.pbm`, monitoreo analógico de batería en hilo paralelo (`_thread`), calibración persistente del pulso (`config.txt`) y disparo aislado mediante relé **5V SPDT (`HK4100F-DC5V-SHG`)** gobernado por MOSFET **`AO3400A`**.

<p align="center">
  <img src="liar_taser_v2/previews/liar_taser_v2_3d_iso_top.png" alt="Vista 3D isométrica superior de la PCB Liar Taser v2.0" width="48%">
  <img src="liar_taser_v2/previews/liar_taser_v2_3d_iso_bottom.png" alt="Vista 3D isométrica inferior de la PCB Liar Taser v2.0" width="48%">
</p>

---

## Estado y Limitaciones

- **Estado actual del repositorio:** `v2.0.0` — Firmware base MicroPython (`main.py`, `ssd1306.py`, sprites `.pbm`) + **diseño completo de PCB v2.0 en KiCad 10** (`liar_taser_v2/`), verificado con **0 errores DRC y 0 errores ERC**, ruteado **100 % en `B.Cu` con 0 vías** para fresado CNC en **Makera Carvera Air**.
- **Contenido incluido:**
  - Firmware principal MicroPython ([`main.py`](main.py)), driver OLED ([`ssd1306.py`](ssd1306.py)), 9 sprites Netpbm `P4` (`128×64`), imagen fuente `skull.png` y plantilla [`config.txt.example`](config.txt.example).
  - Proyecto KiCad 10 completo en [`liar_taser_v2/`](liar_taser_v2/): esquemático, layout PCB, netlist, huellas CNC personalizadas (`footprints/LiarTaser_CNC_Custom.pretty/`), modelos 3D (`.wrl` y `.step`), tabla de conexiones ([`liar_taser_v2_connections.md`](liar_taser_v2/liar_taser_v2_connections.md)), reportes DRC/ERC (`logs/`), paquete de fabricación (Gerbers, `.drl`, `pos_all.csv`, `.dsn`) y vistas previas 3D/CAM (`previews/`).
  - Pruebas automatizadas de integridad de firmware, sprites y PCB ([`tests/test_liar_taser_artifacts.py`](tests/test_liar_taser_artifacts.py)) y flujo CI ([`.github/workflows/ci.yml`](.github/workflows/ci.yml)).
- **Limitaciones y notas técnicas conocidas:**
  - **Archivo `config.txt` obligatorio en el RP2040:** Al iniciar, `main.py` lee `config.txt`. Copia `config.txt.example` como `config.txt` en la memoria flash del Pico antes del primer arranque.
  - **Unidad de tiempo de `shot(time)`:** Aunque el menú de calibración muestra `shoot(ms):`, `shot(time)` ejecuta `sleep(time * 0.01)`, por lo que cada unidad equivale a **10 ms** (ej. `10` = `100 ms`).
  - **Importación de `machine`:** La línea 1 de `main.py` hace `from machine import Pin, I2C, ADC`, mientras las líneas 13–17 usan `machine.Pin(...)`. Si tu compilación de MicroPython no expone `machine` en el ámbito global, agrega `import machine` al inicio o sustituye por `Pin(...)`.
  - **Divisor de batería v2.0 (`20 kΩ` / `51 kΩ`):** La PCB v2.0 actualiza el divisor de `GP28` a `R1 = 20 kΩ (1 %)` y `R2 = 51 kΩ (1 %)` + `C6 = 100 nF` (relación `51/71 ≈ 0.7183`, equivalente al `2 kΩ`/`5 kΩ` original `5/7 ≈ 0.7143`, garantizando `≤ 3.05 V` en `GP28` a `4.2 V` con 10× menor consumo de corriente).
  - **Carcasa 3D pendiente:** El diseño mecánico de la carcasa aún no se incluye en el repositorio.

---

## Arquitectura del Sistema y Flujo del Juego

```mermaid
flowchart LR
    subgraph PWR["Alimentación Externa (Cableada a J_PWR)"]
        BAT["Batería Li-Ion 1S<br/>(3.7 V nom / 4.2 V máx)"] --> CHG["Cargador TP4056"]
        CHG --> SW["Interruptor General SPST"]
        SW -->|"BAT_SENSE (sin consumo en OFF)"| JPWR
        SW --> BOOST["Módulo Step-Up 5.0 V"]
        BOOST -->|"+5V / GND"| JPWR["J_PWR (1×3)"]
    end

    subgraph PCB["PCB Liar Taser v2.0 (51.0 × 52.5 mm · Carvera Air)"]
        JPWR -->|"R1 20kΩ / R2 51kΩ + C6"| PICO["Raspberry Pi Pico<br/>(RP2040 · Headers 16 pines)"]
        JPWR -->|"D2 SS14 → VSYS"| PICO
        JPWR -->|"+5V + C1 100µF"| RELAY["Relé K1 5V SPDT<br/>HK4100F-DC5V-SHG"]
        PICO -->|"GP18 → R3/R4 → Q1 AO3400A"| RELAY
        RELAY --- D1["D1 SS14 Flyback<br/>+ D3 LED Rojo SHOT"]
        PICO <-->|"I2C0 (GP16/GP17)"| JOLED["J_OLED (1×4)"]
        PICO <-->|"GP13/GP14/GP15"| JBTNS["J_BTNS (1×4)"]
        RELAY -->|"Zona aislada ≥ 3.0 mm"| JREL["J_RELAY (COM / NO / NC)"]
    end

    JOLED --> OLED["OLED SSD1306<br/>128×64 I2C"]
    JBTNS --> BTNS["3 Pulsadores<br/>TRIG / LIAR / PASS"]
    JREL --> HV["Transformador Externo 110V–24V<br/>+ Excitación Independiente"]
```

### Máquina de estados del firmware (`main.py`)

```mermaid
stateDiagram-v2
    [*] --> Arranque: Energizar RP2040 + leer config.txt
    Arranque --> Calibracion: liar_ y pass_ presionados al inicio
    Arranque --> Intro: Arranque normal (fox2.pbm + "Taser bars")

    Calibracion --> Calibracion: pass_ (+1) / liar_ (-1) / trig_ (prueba pulso)

    Intro --> SeleccionJugadores: Espera 1 s
    SeleccionJugadores --> PrepararPartida: trig_ confirma (2 a 8 jugadores)
    PrepararPartida --> ElegirObjetivo: Cilindro de 6 tiros + recámara letal por jugador

    ElegirObjetivo --> ConfirmarDisparo: trig_ selecciona P1..Pn
    ConfirmarDisparo --> ElegirObjetivo: pass_ (cancelar / deshacer)
    ConfirmarDisparo --> DisparoLetal: trig_ y coincide recámara letal
    ConfirmarDisparo --> DisparoVacio: trig_ y recámara vacía

    DisparoVacio --> ElegirObjetivo: Resta 1 tiro y muestra shotsN.pbm (5 s)
    DisparoLetal --> EvaluarGanador: Activa GP18 (K1 + D3) + skull.pbm ("dead")

    EvaluarGanador --> ElegirObjetivo: Quedan > 1 jugadores
    EvaluarGanador --> PantallaGanador: Queda 1 jugador (crown.pbm animado)
    PantallaGanador --> Intro: Presionar pass_ para nueva partida
```

---

## Estructura de Carpetas

```text
.
├── .github/workflows/ci.yml                        # CI: integridad de firmware, sprites y PCB v2.0
├── liar_taser_v2/                                  # Proyecto hardware PCB v2.0 (KiCad 10 / Carvera Air)
│   ├── 3dmodels/                                   # Modelos 3D VRML personalizados (Pico, relé, bornera)
│   ├── footprints/LiarTaser_CNC_Custom.pretty/     # Huellas CNC personalizadas (Pico 16p, M2, TP, relé)
│   ├── logs/                                       # Reportes limpios DRC (drc_report.json) y ERC
│   ├── manufacturing/                              # Paquete de manufactura CNC/FAB
│   │   ├── gerbers/                                # Gerbers (.gtl, .gbl, .gto, .gm1...), .drl y mapa taladros
│   │   ├── liar_taser_v2.dsn                       # Specctra DSN (sanitizado)
│   │   └── pos_all.csv                             # Coordenadas Pick & Place de todos los componentes
│   ├── previews/                                   # Renders 3D PNG, mapa CNC CAM, esquemático PDF/SVG y STEP
│   ├── fp-lib-table                                # Tabla local de librerías KiCad (${KIPRJMOD})
│   ├── liar_taser_v2.kicad_pro                     # Archivo de proyecto KiCad 10
│   ├── liar_taser_v2.kicad_sch                     # Esquemático editable
│   ├── liar_taser_v2.kicad_pcb                     # Layout de PCB (51.0 × 52.5 mm · 100 % B.Cu · 0 vías)
│   ├── liar_taser_v2.net                           # Netlist eléctrica
│   └── liar_taser_v2_connections.md                # Lista de componentes y tabla completa de redes
├── tests/
│   └── test_liar_taser_artifacts.py                # Pruebas automatizadas de firmware, PBM y PCB v2.0
├── main.py                                         # Firmware principal MicroPython (RP2040)
├── ssd1306.py                                      # Driver OLED SSD1306 (I2C y SPI)
├── config.txt.example                              # Plantilla de configuración de duración de pulso
├── crown.pbm / fox2.pbm / skull.pbm / shots1–6.pbm # Sprites monocromáticos 128×64 (Netpbm P4)
├── skull.png                                       # Imagen fuente de la calavera
├── CHANGELOG.md                                    # Historial de versiones
├── LICENSE                                         # Licencia MIT
├── .gitignore                                      # Exclusiones KiCad, Python y archivos locales
└── README.md                                       # Este documento
```

---

## Hardware PCB v2.0 (CNC Carvera Air)

![Mapa CNC CAM de Liar Taser v2.0](liar_taser_v2/previews/liar_taser_v2_cnc_cam_map.png)

### Características mecánicas y de ruteo
- **Dimensiones de placa:** `51.0 × 52.5 mm` con margen perimetral de sujeción de `2.5 mm` (`46.0 × 47.5 mm` área útil) y ventana central sin cobre en `F.Cu` respetada.
- **Ruteo CNC:** **100 % en `B.Cu`** (cobre expuesto inferior) con **0 vías**, broca unificada de **`1.0 mm`** para todos los pines THT y **`2.0 mm`** para los 2 orificios de montaje `M2` (`H1`, `H2`).
- **Aislamiento de relé:** Zona exclusiva sin plano de tierra con separación `≥ 3.0 mm` alrededor de `K1` y `J_RELAY`.
- **Verificación KiCad 10:** `0` violaciones DRC, `0` ítems sin conectar (`logs/drc_report.json`) y `0` errores/advertencias ERC.

### Lista de Materiales (BOM)

#### A. Componentes en la PCB

| Montaje | Ref | Cantidad | Componente / Valor | Encapsulado / Notas |
| :--- | :--- | :---: | :--- | :--- |
| **THT (`TOP`)** | `U1` | 1 | **Raspberry Pi Pico (RP2040)** | Headers hembra `2.54 mm` en 4 segmentos parciales: `1×2`, `1×4`, `1×4` y `1×6` (16 pines) |
| **THT (`TOP`)** | `K1` | 1 | **Relé 5V SPDT `HK4100F-DC5V-SHG`** | O equivalente exacto `HJR-4102-L-5V` (`3 A`, 6 pines) |
| **THT (`TOP`)** | `C1` | 1 | Capacitor electrolítico **`100 µF / 16 V`** | Radial `Ø5 mm`, paso `2.50 mm` (reserva de corriente en `+5V_IN`) |
| **THT (`TOP`)** | `J_PWR` | 1 | Header `1×3` (`2.54 mm`) o cable directo | `+5V`, `GND`, `BAT` (`BAT_SENSE`) |
| **THT (`TOP`)** | `J_OLED` | 1 | Header `1×4` (`2.54 mm`) o cable directo | `GND`, `3V3`, `SCL` (`GP17`), `SDA` (`GP16`) |
| **THT (`TOP`)** | `J_BTNS` | 1 | Header `1×4` (`2.54 mm`) o cable directo | `TRG` (`GP13`), `GND`, `LIR` (`GP14`), `PAS` (`GP15`) |
| **THT (`TOP`)** | `J_RELAY` | 1 | Pads / bornera `1×3` paso `5.08 mm` | `COM`, `NO`, `NC` (si usas bornera con pines `> 1.0 mm`, repasa el barreno) |
| **SMD (`BOTTOM`)** | `Q1` | 1 | MOSFET N-ch lógico **`AO3400A`** | `SOT-23` (driver de bobina desde `GP18`) |
| **SMD (`BOTTOM`)** | `D1`, `D2` | 2 | Diodo Schottky **`SS14`** | `SMA` (`D1` *flyback* de bobina, `D2` protección/aislamiento `VSYS`) |
| **SMD (`BOTTOM`)** | `D3` | 1 | LED rojo indicador **`SHOT`** | `1206` (indica disparo activo en paralelo con la bobina) |
| **SMD (`BOTTOM`)** | `R1`–`R5` | 5 | Resistencias `1206` | `R1=20 kΩ 1%`, `R2=51 kΩ 1%`, `R3=220 Ω`, `R4=10 kΩ`, `R5=1 kΩ` |
| **SMD (`BOTTOM`)** | `R6`–`R8` | 3 | Resistencias puente **`0 Ω`** | `1206` (o 3 puentes cortos de alambre para cruces en `B.Cu`) |
| **SMD (`BOTTOM`)** | `C3` | 1 | Capacitor cerámico **`22 µF / 16 V`** | `1206` (filtrado en `VSYS`) |
| **SMD (`BOTTOM`)** | `C2`, `C4`–`C6` | 4 | Capacitores cerámicos **`100 nF`** | `1206` (desacoplo `+5V`, `VSYS`, `+3V3` y filtro ADC `GP28`) |

#### B. Módulos y periféricos externos (por cable)
- **Energía:** Batería Li-Ion/LiPo 1S (`3.7 V`) + módulo cargador (ej. **TP4056**) + **interruptor general SPST** + módulo **Step-Up a `5.0 V`**.
- **Interfaz:** Pantalla **OLED SSD1306 128×64 I2C** (orden `GND-VCC-SCL-SDA`) + **3 pulsadores** normalmente abiertos (`TRIG`, `LIAR`, `PASS`).
- **Etapa de disparo:** Transformador externo **`110V–24V`** y su alimentación de excitación (derivada de `5 V` o pila/step-up independiente).

### Mapa de Pines (RP2040)

| Pin GPIO | Pin físico Pico | Función en Firmware | Conector / Red PCB v2.0 |
| :--- | :---: | :--- | :--- |
| `GP13` | `17` | `trig_` (`Enter` / gatillo, `PULL_UP`) | `J_BTNS.1` (`BTN_TRIG`) |
| `GP14` | `19` | `liar_` (`-` / anterior, `PULL_UP`) | `J_BTNS.3` (`BTN_LIAR`) |
| `GP15` | `20` | `pass_` (`+` / siguiente / cancelar, `PULL_UP`) | `J_BTNS.4` (`BTN_PASS`) |
| `GP16` | `21` | `I2C0 SDA` (OLED `0x3C`, `400 kHz`) | `J_OLED.4` (`I2C0_SDA`) |
| `GP17` | `22` | `I2C0 SCL` (OLED `0x3C`, `400 kHz`) | `J_OLED.3` (`I2C0_SCL`) |
| `GP18` | `24` | `shot_` (control MOSFET `Q1` → relé `K1`) | `TP5` / `RELAY_CTRL` |
| `GP28` | `34` | `A_baterry` (`ADC2`, divisor `R1 20 kΩ` / `R2 51 kΩ`) | `TP6` / `BAT_ADC` ← `J_PWR.3` |
| `3V3(OUT)` | `36` | Alimentación regulada OLED | `J_OLED.2` / `TP4` |
| `VSYS` | `39` | Alimentación del Pico desde `+5V_IN` vía `D2 (SS14)` | `TP3` / `VSYS` |

---

## Fabricación CNC en Makera Carvera Air

1. **Alineación:** Usa [`liar_taser_v2-Edge_Cuts.gm1`](liar_taser_v2/manufacturing/gerbers/liar_taser_v2-Edge_Cuts.gm1) (`51.0 × 52.5 mm`) únicamente como referencia de origen; **no freses el contorno** y sujeta la placa por el margen perimetral de `2.5 mm`.
2. **Cara `BOTTOM` (cobre expuesto):** Fresa el aislamiento con fresa V-bit **`0.2 mm × 30°`** usando [`liar_taser_v2-B_Cu.gbl`](liar_taser_v2/manufacturing/gerbers/liar_taser_v2-B_Cu.gbl).
3. **Barrenado:** Ejecuta [`liar_taser_v2.drl`](liar_taser_v2/manufacturing/gerbers/liar_taser_v2.drl) con broca **`1.0 mm`** (todos los THT) y **`2.0 mm`** (los 2 barrenos `M2` NPTH `H1`/`H2`).
4. **Cara `TOP` (máscara verde):**
   - Si tu placa tiene cobre continuo bajo la máscara verde, corre [`liar_taser_v2-F_Cu.gtl`](liar_taser_v2/manufacturing/gerbers/liar_taser_v2-F_Cu.gtl) (aísla anillos *antipad* alrededor de pines no-`GND` y despeja la zona del relé).
   - Graba las etiquetas con láser usando [`liar_taser_v2-F_Silkscreen.gto`](liar_taser_v2/manufacturing/gerbers/liar_taser_v2-F_Silkscreen.gto).

---

## Cableado Externo y Puesta en Marcha Segura

### Cableado externo
1. **Alimentación (`J_PWR`):**
   - Conecta la batería al cargador (**TP4056**) e instala el **interruptor general SPST** en la salida positiva (`OUT+`).
   - **Después** del interruptor, lleva un cable directo al pin **`BAT`** (`J_PWR.3`) para medición en `GP28` sin consumo en apagado, y alimenta la entrada del **Step-Up 5V**.
   - Conecta la salida del Step-Up a **`+5V`** (`J_PWR.1`) y **`GND`** (`J_PWR.2`) con tierra común.
2. **OLED (`J_OLED`):** `GND → GND`, `3V3 → VCC`, `SCL → SCL`, `SDA → SDA` *(verifica el serigrafiado de tu módulo OLED antes de energizar)*.
3. **Botones (`J_BTNS`):** Un terminal de cada pulsador va a **`GND`** común (`J_BTNS.2`) y el otro a **`TRG`** (`GP13`), **`LIR`** (`GP14`) y **`PAS`** (`GP15`).
4. **Transformador (`J_RELAY`):** Usa **`COM`** y **`NO`** como interruptor en serie con el devanado de `24 V` del transformador y su fuente de excitación.

### Puesta en marcha segura (en 3 pasos)
1. **Prueba lógica por USB (sin batería ni transformador):** Conecta el Pico por Micro-USB, carga MicroPython + `main.py` + `ssd1306.py` + `config.txt` + `*.pbm`, y verifica que encienda la OLED y respondan los 3 botones. *(Gracias al diodo `D2`, el relé no se energiza por USB).*
2. **Prueba de potencia y relé (batería + Step-Up, sin transformador):** Enciende el interruptor y verifica los *Test Points* en `B.Cu` (referencia `TP1 = GND`):
   - `TP2 (+5V)` ≈ `5.0 V`
   - `TP3 (VSYS)` ≈ `4.6–4.8 V`
   - `TP4 (+3V3)` ≈ `3.3 V`
   - `TP6 (GP28)` `≤ 3.05 V`
   - Dispara una prueba (o usa el modo calibración) y confirma que enciende el **LED rojo `D3`**, suena el *click* de `K1`, hay continuidad entre `COM` y `NO` y el Pico no se reinicia.
3. **Conexión final del transformador:** Con el equipo apagado, conecta el circuito externo del transformador en `COM` y `NO`, manteniéndolo físicamente aislado de la electrónica lógica y de la interfaz de usuario.

---

## Instalación del Firmware y Modos Especiales

1. Instala **MicroPython** en la **Raspberry Pi Pico (RP2040)**.
2. Crea tu configuración local:
   ```bash
   cp config.txt.example config.txt
   ```
3. Sube a la raíz de la flash del Pico (`Thonny` / `mpremote`): `main.py`, `ssd1306.py`, `config.txt` y todos los archivos `*.pbm`.
4. **Modo de calibración de pulso:** Mantén presionados **`liar_` + `pass_`** al encender la placa para ajustar el valor guardado en `config.txt` (`pass_` = `+1`, `liar_` = `-1`, `trig_` = pulso de prueba).
5. **Lectura de voltaje de batería:** Durante el juego, mantén presionados **`pass_` + `liar_`** durante ~`1.5 s` para que el hilo paralelo (`p_analog_battery`) muestre el voltaje en la esquina inferior derecha de la OLED.

---

## Verificación Automatizada

Ejecuta las pruebas de integridad de firmware, sprites `.pbm`, archivos KiCad 10, Gerbers, CSV de posicionamiento, reporte DRC (`0` violaciones) y vistas previas:

```bash
python3 -m unittest discover -s tests -v
```

---

## Licencia

Distribuido bajo licencia **MIT**. Consulta el archivo [`LICENSE`](LICENSE) para más detalles.
