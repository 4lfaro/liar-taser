# Liar Taser ("Taser Bars" — Juego Multijugador en MicroPython para RP2040)

> [!CAUTION]
> **ADVERTENCIA DE SEGURIDAD ELÉCTRICA / ALTO VOLTAJE**
> Este repositorio contiene el firmware de un dispositivo experimental de entretenimiento inspirado en la mecánica de ruleta rusa de *Liar's Bar*, que conmuta una salida de disparo (`GP18`). **Los circuitos de descarga eléctrica o alto voltaje pueden causar lesiones graves o interferir con dispositivos médicos (marcapasos, desfibriladores, etc.).**
> - Nunca utilices este firmware con personas con afecciones cardíacas, embarazadas o sin consentimiento informado.
> - Aísla adecuadamente la etapa de potencia respecto al microcontrolador (optocoplador / MOSFET / relé) y prueba siempre primero con un LED o zumbador (*buzzer*) como carga segura antes de conectar cualquier actuador real.
> - El uso de este código y cualquier hardware asociado es bajo exclusiva responsabilidad del usuario.

Firmware en **MicroPython** (diseñado para **Raspberry Pi Pico / RP2040**) que implementa **Taser Bars**, un juego de mesa/fiesta multijugador de 2 a 8 jugadores con interfaz gráfica en pantalla **OLED SSD1306 (128×64 I2C)**, sprites monocromáticos en formato `.pbm`, lectura de voltaje de batería en hilo paralelo (`_thread`) y calibración persistente del tiempo de pulso mediante `config.txt`.

---

## Estado y Limitaciones

- **Estado actual del repositorio:** `v1.0.0` — Firmware base funcional (`main.py`), driver OLED (`ssd1306.py`) y conjunto completo de sprites `.pbm` (`128×64`).
- **Contenido incluido:**
  - Lógica principal del juego, calibración y lectura de batería ([`main.py`](main.py)).
  - Driver MicroPython para pantallas OLED SSD1306 I2C/SPI ([`ssd1306.py`](ssd1306.py)).
  - Sprites binarios Netpbm `P4` (`128×64`): `fox2.pbm`, `skull.pbm`, `crown.pbm` y `shots1.pbm`–`shots6.pbm`, además del recurso fuente `skull.png`.
  - Plantilla de configuración de duración de pulso ([`config.txt.example`](config.txt.example)), pruebas automatizadas ([`tests/test_liar_taser_artifacts.py`](tests/test_liar_taser_artifacts.py)) y CI ([`.github/workflows/ci.yml`](.github/workflows/ci.yml)).
- **Limitaciones y detalles técnicos conocidos:**
  - **Archivo `config.txt` obligatorio en el microcontrolador:** Al iniciar, `main.py` abre `config.txt` en modo lectura. Debes copiar `config.txt.example` como `config.txt` en la memoria flash del RP2040 antes del primer arranque.
  - **Unidad de tiempo de `shot(time)`:** Aunque la pantalla de calibración muestra `shoot(ms):`, la función `shot(time)` ejecuta `sleep(time * 0.01)`, por lo que cada unidad equivale realmente a **10 ms** (ej. un valor `10` en `config.txt` genera un pulso de `100 ms`).
  - **Importación de `machine`:** La línea 1 importa `from machine import Pin, I2C, ADC`, mientras las líneas 13–17 referencian `machine.Pin(...)`. En entornos MicroPython donde `machine` no esté pre-cargado en el espacio global, añade `import machine` al inicio de `main.py` o usa directamente `Pin(...)`.
  - **Planos de hardware y PCB:** El esquemático electrónico completo y el diseño de carcasa no están incluidos aún en este repositorio; el pinout está documentado abajo a partir del firmware.

---

## Arquitectura y Flujo del Juego

```mermaid
stateDiagram-v2
    [*] --> Arranque: Energizar RP2040 + leer config.txt
    Arranque --> Calibracion: liar_ y pass_ presionados al inicio
    Arranque --> Intro: Arranque normal (fox2.pbm + "Taser bars")

    Calibracion --> Calibracion: pass_ (+1) / liar_ (-1) / trig_ (prueba pulso)

    Intro --> SeleccionJugadores: Espera 1 s
    SeleccionJugadores --> PrepararPartida: trig_ confirma (2 a 8 jugadores)
    PrepararPartida --> ElegirObjetivo: Asigna cilindro de 6 tiros + bala aleatoria por jugador

    ElegirObjetivo --> ConfirmarDisparo: trig_ selecciona P1..Pn
    ConfirmarDisparo --> ElegirObjetivo: pass_ (cancelar / deshacer)
    ConfirmarDisparo --> DisparoLetal: trig_ y coincide recámara letal
    ConfirmarDisparo --> DisparoVacio: trig_ y recámara vacía

    DisparoVacio --> ElegirObjetivo: Resta 1 tiro restante y muestra shotsN.pbm (5 s)
    DisparoLetal --> EvaluarGanador: Activa GP18 + muestra skull.pbm ("dead") y elimina jugador

    EvaluarGanador --> ElegirObjetivo: Quedan > 1 jugadores
    EvaluarGanador --> PantallaGanador: Queda 1 jugador (crown.pbm animado)
    PantallaGanador --> Intro: Presionar pass_ para nueva partida
```

### Estructura de carpetas

```text
.
├── .github/workflows/ci.yml              # CI: validación de sintaxis Python, sprites PBM y documentación
├── tests/
│   └── test_liar_taser_artifacts.py      # Pruebas automatizadas de integridad del proyecto
├── main.py                               # Firmware principal MicroPython (RP2040)
├── ssd1306.py                            # Driver OLED SSD1306 (I2C y SPI)
├── config.txt.example                    # Plantilla de configuración de duración de pulso
├── crown.pbm                             # Sprite ganador (128x64 monocromo P4)
├── fox2.pbm                              # Sprite pantalla principal / selección (128x64 P4)
├── skull.pbm                             # Sprite eliminación / "dead" (128x64 P4)
├── skull.png                             # Imagen fuente de la calavera (298x288 PNG)
├── shots1.pbm ... shots6.pbm             # Sprites indicadores de 1 a 6 disparos (128x64 P4)
├── CHANGELOG.md                          # Registro de versiones
├── LICENSE                               # Licencia MIT
├── .gitignore                            # Exclusiones locales y de respaldo
└── README.md                             # Este documento
```

---

## Hardware y Mapa de Pines (RP2040 / Raspberry Pi Pico)

| Pin GPIO | Función en Firmware | Dirección / Modo | Descripción |
| :--- | :--- | :--- | :--- |
| `GP16` | `I2C(0) SDA` | Bidireccional (`400 kHz`) | Línea de datos I2C hacia la pantalla OLED SSD1306 (`0x3C`) |
| `GP17` | `I2C(0) SCL` | Salida reloj (`400 kHz`) | Línea de reloj I2C hacia la pantalla OLED SSD1306 (`0x3C`) |
| `GP15` | `pass_` | Entrada `PULL_UP` (activo en `0`) | Botón **`+`** / siguiente jugador / cancelar disparo / reiniciar tras ganador |
| `GP14` | `liar_` | Entrada `PULL_UP` (activo en `0`) | Botón **`-`** / jugador anterior |
| `GP13` | `trig_` | Entrada `PULL_UP` (activo en `0`) | Botón **`Enter` / Gatillo** (confirmar menú y disparar) |
| `GP18` | `shot_` | Salida digital (arranca `LOW`) | Señal de activación hacia la etapa de potencia/disparo (o LED/buzzer de prueba) |
| `GP28` | `A_baterry` (`ADC2`) | Entrada analógica 16 bits | Medición de voltaje de batería vía divisor resistivo `2 kΩ` / `5 kΩ` |

### Divisor resistivo para lectura de batería (`GP28`)

El código documenta el divisor resistivo conectado al pin analógico `GP28`:

```text
Batería (+) ──[ 2000 Ω ]──┬── GP28 (ADC)
                          │
                     [ 5000 Ω ]
                          │
Batería (-) ──────────────┴── GND
```

- Al mantener presionados **`pass_` (`GP15`) + `liar_` (`GP14`)** simultáneamente durante **~1.5 s**, el hilo secundario (`p_analog_battery`) toma 15 muestras ADC, calcula el voltaje estimado y lo imprime en la esquina inferior derecha del OLED (`x=70, y=55`) y por consola serial.

---

## Instalación y Despliegue en el Microcontrolador

1. Instala **MicroPython** en tu placa **Raspberry Pi Pico (RP2040)**.
2. Crea una copia local de configuración a partir de la plantilla:
   ```bash
   cp config.txt.example config.txt
   ```
   *(Ajusta el entero dentro de `config.txt` recordando que `valor * 10 ms` es la duración del pulso; ej. `10` = `100 ms`).*
3. Sube a la raíz del sistema de archivos del RP2040 (usando **Thonny**, **mpremote** o **ampy**) los siguientes archivos:
   - `main.py`
   - `ssd1306.py`
   - `config.txt`
   - Todos los archivos `*.pbm` (`crown.pbm`, `fox2.pbm`, `skull.pbm`, `shots1.pbm`–`shots6.pbm`)
   - *(No es necesario subir `skull.png`, `README.md`, `tests/` ni `config.txt.example` a la memoria flash del microcontrolador).*
4. Reinicia la placa para iniciar el juego automáticamente.

### Modo de calibración de pulso

- Mantén presionados **`liar_` + `pass_`** mientras enciendes la placa.
- Aparecerá la pantalla `time for the shoot(ms):` con el valor almacenado en `config.txt`.
- Usa `pass_` para incrementar (`+1`), `liar_` para decrementar (`-1`) y `trig_` para ejecutar un pulso de prueba. Cada ajuste se guarda inmediatamente en `config.txt`.

---

## Verificación Automatizada

Ejecuta las pruebas de integridad (sintaxis de scripts MicroPython, cabeceras y dimensiones `128×64` de los 9 sprites `.pbm`, y verificación de archivos requeridos):

```bash
python3 -m unittest discover -s tests -v
```

---

## Licencia

Distribuido bajo licencia **MIT**. Consulta el archivo [`LICENSE`](LICENSE) para más detalles.
