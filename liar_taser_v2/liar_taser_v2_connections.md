# Guía de Conexiones y BOM — liar_taser_v2 (CNC Carvera Air)

## 1. Lista de Componentes

| Ref | Valor | Footprint |
| :--- | :--- | :--- |
| `C1` | `100uF_16V` | `Capacitor_THT:CP_Radial_D5.0mm_P2.50mm` |
| `C2` | `100nF` | `Capacitor_SMD:C_1206_3216Metric_Pad1.33x1.80mm_HandSolder` |
| `C3` | `22uF_16V` | `Capacitor_SMD:C_1206_3216Metric_Pad1.33x1.80mm_HandSolder` |
| `C4` | `100nF` | `Capacitor_SMD:C_1206_3216Metric_Pad1.33x1.80mm_HandSolder` |
| `C5` | `100nF` | `Capacitor_SMD:C_1206_3216Metric_Pad1.33x1.80mm_HandSolder` |
| `C6` | `100nF` | `Capacitor_SMD:C_1206_3216Metric_Pad1.33x1.80mm_HandSolder` |
| `D1` | `SS14` | `Diode_SMD:D_SMA_Handsoldering` |
| `D2` | `SS14` | `Diode_SMD:D_SMA_Handsoldering` |
| `D3` | `RED_SHOT` | `LED_SMD:LED_1206_3216Metric_Pad1.42x1.75mm_HandSolder` |
| `H1` | `M2_NPTH` | `LiarTaser_CNC_Custom:MountingHole_2.0mm_M2_CNC` |
| `H2` | `M2_NPTH` | `LiarTaser_CNC_Custom:MountingHole_2.0mm_M2_CNC` |
| `J_BTNS` | `BTNS_3X` | `Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical` |
| `J_OLED` | `OLED_I2C` | `Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical` |
| `J_PWR` | `5V_GND_BATSENSE` | `Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical` |
| `J_RELAY` | `COM_NO_NC` | `LiarTaser_CNC_Custom:RelayOut_1x03_P5.08mm_CNC` |
| `K1` | `HK4100F_5V` | `Relay_THT:Relay_SPDT_HJR-4102` |
| `Q1` | `AO3400A` | `Package_TO_SOT_SMD:SOT-23_Handsoldering` |
| `R1` | `20k_1%` | `Resistor_SMD:R_1206_3216Metric_Pad1.30x1.75mm_HandSolder` |
| `R2` | `51k_1%` | `Resistor_SMD:R_1206_3216Metric_Pad1.30x1.75mm_HandSolder` |
| `R3` | `220R` | `Resistor_SMD:R_1206_3216Metric_Pad1.30x1.75mm_HandSolder` |
| `R4` | `10k` | `Resistor_SMD:R_1206_3216Metric_Pad1.30x1.75mm_HandSolder` |
| `R5` | `1k` | `Resistor_SMD:R_1206_3216Metric_Pad1.30x1.75mm_HandSolder` |
| `R6` | `0R` | `Resistor_SMD:R_1206_3216Metric_Pad1.30x1.75mm_HandSolder` |
| `R7` | `0R` | `Resistor_SMD:R_1206_3216Metric_Pad1.30x1.75mm_HandSolder` |
| `R8` | `0R` | `Resistor_SMD:R_1206_3216Metric_Pad1.30x1.75mm_HandSolder` |
| `TP1` | `TP_GND` | `LiarTaser_CNC_Custom:TestPoint_Pad_1.5x1.5mm_CNC` |
| `TP2` | `TP_5V` | `LiarTaser_CNC_Custom:TestPoint_Pad_1.5x1.5mm_CNC` |
| `TP3` | `TP_VSYS` | `LiarTaser_CNC_Custom:TestPoint_Pad_1.5x1.5mm_CNC` |
| `TP4` | `TP_3V3` | `LiarTaser_CNC_Custom:TestPoint_Pad_1.5x1.5mm_CNC` |
| `TP5` | `TP_GP18` | `LiarTaser_CNC_Custom:TestPoint_Pad_1.5x1.5mm_CNC` |
| `TP6` | `TP_GP28` | `LiarTaser_CNC_Custom:TestPoint_Pad_1.5x1.5mm_CNC` |
| `U1` | `RaspberryPi_Pico` | `LiarTaser_CNC_Custom:RaspberryPi_Pico_Partial16_CNC` |

## 2. Tabla de Redes Eléctricas

| Red | Nodos Conectados |
| :--- | :--- |
| **+3V3** | `C5.1`, `J_OLED.2`, `TP4.1`, `U1.36` |
| **+5V_IN** | `C1.1`, `C2.1`, `D1.1`, `D2.2`, `J_PWR.1`, `K1.5`, `R5.1`, `TP2.1` |
| **BAT_ADC** | `R8.2`, `TP6.1`, `U1.34` |
| **BAT_ADC_PRE** | `C6.1`, `R1.2`, `R2.1`, `R8.1` |
| **BAT_SENSE** | `J_PWR.3`, `R1.1` |
| **BTN_LIAR** | `J_BTNS.3`, `U1.19` |
| **BTN_PASS** | `J_BTNS.4`, `U1.20` |
| **BTN_TRIG** | `J_BTNS.1`, `U1.17` |
| **GND** | `C1.2`, `C2.2`, `C3.2`, `C4.2`, `C5.2`, `C6.2`, `J_BTNS.2`, `J_OLED.1`, `J_PWR.2`, `Q1.2`, `R2.2`, `R4.2`, `TP1.1`, `U1.18`, `U1.23`, `U1.3`, `U1.38` |
| **I2C0_SCL** | `J_OLED.3`, `U1.22` |
| **I2C0_SDA** | `J_OLED.4`, `U1.21` |
| **LED_SHOT_A** | `D3.2`, `R5.2` |
| **RELAY_COIL_DRV** | `D1.2`, `D3.1`, `Q1.3`, `R6.2` |
| **RELAY_COIL_N** | `K1.8`, `R6.1` |
| **RELAY_COM** | `J_RELAY.1`, `K1.12` |
| **RELAY_CTRL** | `R3.2`, `TP5.1`, `U1.24` |
| **RELAY_GATE** | `Q1.1`, `R4.1`, `R7.1` |
| **RELAY_GATE_B** | `R3.1`, `R7.2` |
| **RELAY_NC** | `J_RELAY.3`, `K1.7` |
| **RELAY_NO** | `J_RELAY.2`, `K1.6` |
| **VSYS** | `C3.1`, `C4.1`, `D2.1`, `TP3.1`, `U1.39` |
