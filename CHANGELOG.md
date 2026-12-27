# Changelog

Todos los cambios notables de **Liar Taser** se documentarán en este archivo.

El formato está basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/),
y este proyecto adhiere a [Semantic Versioning](https://semver.org/lang/es/).

## [2.0.0] - 2026-12-26

### Agregado
- Diseño completo de PCB **Liar Taser v2.0** en **KiCad 10** optimizado para fresado CNC en **Makera Carvera Air** (`liar_taser_v2/`):
  - Placa de `51.0 × 52.5 mm` (`46.0 × 47.5 mm` área útil con márgenes de `2.5 mm`), **100 % ruteada en `B.Cu` con 0 vías**, broca THT unificada de `1.0 mm` y 2 barrenos `M2` (`2.0 mm`).
  - Etapa de disparo aislada (`≥ 3.0 mm`) con MOSFET lógico `AO3400A` (`Q1`), relé 5V SPDT `HK4100F-DC5V-SHG` (`K1`), diodo *flyback* `SS14` (`D1`), diodo de aislamiento `VSYS` (`D2`), LED indicador `SHOT` (`D3`) y divisor de batería `20 kΩ / 51 kΩ` (`R1`/`R2`) + `C6 100 nF`.
  - 6 *Test Points* en `B.Cu` (`TP1`–`TP6`), huellas CNC personalizadas (`footprints/LiarTaser_CNC_Custom.pretty/`), modelos 3D (`.wrl` y `.step`), Gerbers/DRL/Pick & Place y renders 3D/mapa CAM en `previews/`.
  - Verificación limpia de diseño: `0` violaciones DRC y `0` errores ERC (`logs/drc_report.json`, `logs/liar_taser_v2_carvera_gen.erc`).
- Pruebas automatizadas extendidas en `tests/test_liar_taser_artifacts.py` para validar los entregables KiCad, Gerbers, `pos_all.csv`, DRC y vistas previas 3D/CAM.

### Cambiado
- Actualización integral de `README.md` con vistas 3D, mapa CNC CAM, lista completa de materiales (PCB + módulos externos), procedimiento de fresado en Carvera Air, cableado externo y puesta en marcha segura en 3 pasos.
- Exclusiones de archivos temporales/respaldos de KiCad añadidas a `.gitignore`.

### Seguridad
- Sanitización de rutas locales absolutas en `manufacturing/liar_taser_v2.dsn` y eliminación de logs temporales del generador SKiDL.

## [1.0.0] - 2026-12-26

### Agregado
- Firmware MicroPython `main.py` con modo juego multijugador (2–8 jugadores), modo de calibración de pulso persistente (`config.txt`) y monitor de batería en hilo paralelo (`_thread`).
- Driver OLED `ssd1306.py` (I2C/SPI) y 9 sprites monocromáticos `128×64` en formato Netpbm `P4` (`fox2.pbm`, `skull.pbm`, `crown.pbm`, `shots1.pbm`–`shots6.pbm`) junto con la imagen fuente `skull.png`.
- Documentación técnica completa con advertencias de seguridad eléctrica (`README.md`), plantilla `config.txt.example`, licencia `MIT` y `.gitignore`.
- Pruebas automatizadas de integridad de código y sprites (`tests/test_liar_taser_artifacts.py`) y flujo CI (`.github/workflows/ci.yml`).
