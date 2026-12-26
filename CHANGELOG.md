# Changelog

Todos los cambios notables de **Liar Taser** se documentarán en este archivo.

El formato está basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/),
y este proyecto adhiere a [Semantic Versioning](https://semver.org/lang/es/).

## [1.0.0] - 2026-12-26

### Agregado
- Firmware MicroPython `main.py` con modo juego multijugador (2–8 jugadores), modo de calibración de pulso persistente (`config.txt`) y monitor de batería en hilo paralelo (`_thread`).
- Driver OLED `ssd1306.py` (I2C/SPI) y 9 sprites monocromáticos `128×64` en formato Netpbm `P4` (`fox2.pbm`, `skull.pbm`, `crown.pbm`, `shots1.pbm`–`shots6.pbm`) junto con la imagen fuente `skull.png`.
- Documentación técnica completa con advertencias de seguridad eléctrica (`README.md`), plantilla `config.txt.example`, licencia `MIT` y `.gitignore`.
- Pruebas automatizadas de integridad de código y sprites (`tests/test_liar_taser_artifacts.py`) y flujo CI (`.github/workflows/ci.yml`).
