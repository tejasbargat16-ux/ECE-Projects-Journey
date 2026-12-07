# 04 - Ultrasonic Distance Meter

![Platform](https://img.shields.io/badge/Platform-Arduino%20Uno%20R3-blue)
![Simulator](https://img.shields.io/badge/Simulator-BenchTwin%203.81.0%20%7C%20Wokwi-green)
![Level](https://img.shields.io/badge/Level-Intermediate-yellow)

## Aim
To measure distance using an HC-SR04 ultrasonic sensor, display it on a 16x2 I2C LCD, and sound a buzzer when an object is closer than a set threshold (`20.0 cm`).

## Simulation & Visual Previews

### BenchTwin 3D Circuit Simulation
![BenchTwin 3D Simulation — Arduino Uno, HC-SR04, Buzzer, Breadboard, and 16x2 I2C LCD](./benchtwin-project-4.png)

*BenchTwin 3.81.0 3D workspace showing the Arduino Uno R3, HC-SR04 ultrasonic sensor (`Sonar 1`, `distance = 17 cm`), passive piezo buzzer (`Buzzer 1`), half+ breadboard (`BB1`), and 16x2 I2C LCD (`DS1`, displaying `Distance: 17.3 cm`). Circuit checks: **All clear: the circuit checks found nothing to fix.** (`5 parts, 12 wires`).*

### BenchTwin Schematic
![BenchTwin Project 4 Schematic](./benchtwin-project-4-schematic.svg)

*Vector schematic exported from BenchTwin ([`benchtwin-project-4-schematic.svg`](./benchtwin-project-4-schematic.svg); also included on page 2 of [`BenchTwin Project 4 – project report.pdf`](./BenchTwin%20Project%204%20%E2%80%93%20project%20report.pdf)).*

## Components
| Component | Quantity | Purpose |
|-----------|----------|---------|
| Arduino Uno R3 | 1 | Microcontroller (`Uno 1`) |
| HC-SR04 ultrasonic distance sensor | 1 | Distance sensing (`Sonar 1`) |
| 16x2 LCD with PCF8574 I2C backpack | 1 | Distance display (`DS1`, green backlight, address `0x27`) |
| Passive piezo buzzer, 12 mm | 1 | Proximity alert (`Buzzer 1`) |
| Breadboard half+ (400 pts) | 1 | Wiring & power distribution (`BB1`) |
| Jumper wires (M-M / M-F) | As needed | Connections |
| USB-A to USB-B cable | 1 | Power and code upload |

## System Architecture

### Block Diagram
```text
 ┌────────────┐  TRIG (D9)   ┌──────────────┐  I2C (A4/A5)  ┌────────────┐
 │  HC-SR04   │◄─────────────┤              ├──────────────►│ 16x2 LCD   │
 │ Ultrasonic │  ECHO (D10)  │ Arduino Uno  │               └────────────┘
 │  Sensor    ├─────────────►│              │  D8 / D3      ┌────────────┐
 └────────────┘              │              ├──────────────►│  Buzzer    │
   sends pulse,              └──────┬───────┘               └────────────┘
   returns echo                     │ USB Serial
                                    ▼
                             Serial Monitor
```

### Measurement Principle
```text
 Sensor ))))) sound pulse )))))))))) object
 Sensor <((((( echo        <<<<<<<<<<

 distance = (echo time x speed of sound) / 2
          = (duration_us x 0.0343 cm/us) / 2
```
The division by 2 is needed because the sound travels to the object and back.

### Pin Map (Wokwi & Code)
| Arduino Pin | Connected To | Mode |
|-------------|--------------|------|
| `D9` | HC-SR04 `TRIG` | `OUTPUT` |
| `D10` | HC-SR04 `ECHO` | `INPUT` |
| `D8` | Buzzer (`+`) | `OUTPUT` |
| `A4` (`SDA`) | LCD `SDA` | I2C data |
| `A5` (`SCL`) | LCD `SCL` | I2C clock |
| `5V` | HC-SR04 `VCC`, LCD `VCC` | Power |
| `GND` | HC-SR04 `GND`, LCD `GND`, Buzzer (`−`) | Ground |

### BenchTwin 12-Wire Netlist (as exported)
From [`BenchTwin Project 4 – project report.pdf`](./BenchTwin%20Project%204%20%E2%80%93%20project%20report.pdf) (page 2) and [`benchtwin-project-4.btw`](./benchtwin-project-4.btw):

| # | From | To |
|---|------|----|
| 1 | `Sonar 1 VCC` | `Uno 1 5V` |
| 2 | `Sonar 1 TRIG` | `Uno 1 D9` |
| 3 | `Uno 1 D10` | `Sonar 1 ECHO` |
| 4 | `Sonar 1 GND` | `Uno 1 GND` |
| 5 | `Uno 1 D8` | `BB1 a8` |
| 6 | `Uno 1 GND` | `BB1 d3` |
| 7 | `DS1 GND` | `Uno 1 GND` |
| 8 | `DS1 VCC` | `Uno 1 5V` |
| 9 | `DS1 SDA` | `Uno 1 A4` |
| 10 | `DS1 SCL` | `Uno 1 A5` |
| 11 | `Buzzer 1 +` | `Uno 1 D3` |
| 12 | `Buzzer 1 −` | `Uno 1 GND` |

> **Wiring note:** In [`benchtwin-project-4.btw`](./benchtwin-project-4.btw) and the BenchTwin report, `Buzzer 1 +` is wired to `D3` while `D8` goes to breadboard pin `BB1 a8`, whereas [`Wokwi/code.ino`](./Wokwi/code.ino) and [`Wokwi/diagram.json`](./Wokwi/diagram.json) drive the buzzer on `D8` (`const int BUZZER = 8;`). On physical hardware, connect `Buzzer +` to `D8` (or change `BUZZER` to `3` to match `D3`).

### Software Flow
```text
 START -> setup(): pin modes, Serial (9600), LCD splash ("Distance Meter")
            |
            v
 loop(): send 10 us pulse on TRIG
            |
            v
   measure ECHO high time with pulseIn (30 ms timeout)
            |
            v
   no echo or > 400 cm? --YES--> "Out of range", buzzer OFF
            | NO
            v
   distance = duration x 0.0343 / 2
   show on LCD + Serial
            |
            v
   distance < 20 cm? --YES--> tone(BUZZER, 1000)
            | NO           --> noTone(BUZZER)
            v
   wait 200 ms -> repeat
```

## Code
See [`Wokwi/code.ino`](./Wokwi/code.ino). Required library in [`Wokwi/libraries.txt`](./Wokwi/libraries.txt):
- `LiquidCrystal I2C`

## Working
1. The Arduino sends a `10 µs` `HIGH` pulse on `TRIG` (`D9`).
2. The HC-SR04 emits an ultrasonic burst and raises `ECHO` (`D10`) until the reflected pulse returns.
3. `pulseIn(ECHO, HIGH, 30000)` measures how long `ECHO` stays `HIGH` (with a `30 ms` timeout, ~5 m max).
4. Distance in centimeters is calculated from echo duration and the speed of sound (`0.0343 cm/µs`), then displayed on the LCD (`0x27`) and Serial Monitor (`9600` baud).
5. If distance is below `20.0 cm`, `tone(BUZZER, 1000)` sounds a `1 kHz` alert; if no echo is received or distance exceeds `400 cm`, the LCD displays `Out of range` and mutes the buzzer.

## Simulation
- **BenchTwin:** Circuit checks passed (`All clear: the circuit checks found nothing to fix.`, `5 parts, 12 wires`). Import [`benchtwin-project-4.btw`](./benchtwin-project-4.btw) in [benchtwin.com](https://benchtwin.com) (`Share / Import` or drag onto the bench) to open the live interactive 3D circuit.
- **BenchTwin Report & 3D Models:** [`BenchTwin Project 4 – project report.pdf`](./BenchTwin%20Project%204%20%E2%80%93%20project%20report.pdf) | [`benchtwin-project-4.glb`](./benchtwin-project-4.glb) | [`BenchTwin Project 4.step`](./BenchTwin%20Project%204.step) | [`benchtwin-project-4-schematic.svg`](./benchtwin-project-4-schematic.svg)
- **Wokwi:** Circuit and sketch files are included in [`Wokwi/`](./Wokwi/).

## Source Files & References
| File / Resource | Description |
|-----------------|-------------|
| [`BenchTwin Project 4 – project report.pdf`](./BenchTwin%20Project%204%20%E2%80%93%20project%20report.pdf) | 4-page BenchTwin 3.81.0 report: 3D render, schematic, 12-wire netlist, BOM (`$54.00`), and code |
| [`benchtwin-project-4.btw`](./benchtwin-project-4.btw) | BenchTwin project file (circuit, code, and 3D layout; drag/import into BenchTwin) |
| [`benchtwin-project-4.glb`](./benchtwin-project-4.glb) | Exported 3D glTF binary model of the circuit assembly |
| [`BenchTwin Project 4.step`](./BenchTwin%20Project%204.step) | Exported STEP 3D CAD assembly file |
| [`benchtwin-project-4-schematic.svg`](./benchtwin-project-4-schematic.svg) | Exported BenchTwin vector circuit schematic |
| [`benchtwin-project-4.png`](./benchtwin-project-4.png) | BenchTwin 3D simulation screenshot (`Distance: 17.3 cm`) |
| [`Wokwi/code.ino`](./Wokwi/code.ino) | Arduino sketch |
| [`Wokwi/diagram.json`](./Wokwi/diagram.json) | Wokwi circuit definition |
| [`Wokwi/libraries.txt`](./Wokwi/libraries.txt) | Wokwi library list (`LiquidCrystal I2C`) |
| [`Wokwi/wokwi-project.txt`](./Wokwi/wokwi-project.txt) | Wokwi starter project link note |

## Estimated Cost (from BenchTwin Report)
From [`BenchTwin Project 4 – project report.pdf`](./BenchTwin%20Project%204%20%E2%80%93%20project%20report.pdf) (page 3):

| Part | Qty | Each | Total |
|------|-----|------|-------|
| Arduino Uno R3 *(genuine ~$27, compatible clones ~$10)* | 1 | \$27.00 | \$27.00 |
| HC-SR04 ultrasonic distance sensor | 1 | \$2.00 | \$2.00 |
| Breadboard half+ 400 pts with extra power bus | 1 | \$3.50 | \$3.50 |
| Passive piezo buzzer, 12 mm | 1 | \$0.50 | \$0.50 |
| LCD 1602 (16x2) I2C PCF8574 backpack green backlight | 1 | \$5.00 | \$5.00 |
| Half-size breadboard | 1 | \$5.00 | \$5.00 |
| Jumper wires, male-to-male | 1 | \$4.00 | \$4.00 |
| Jumper wires, male-to-female | 1 | \$4.00 | \$4.00 |
| USB-A to USB-B cable (square "printer" plug) for the Uno | 1 | \$3.00 | \$3.00 |
| **Estimated total** | | | **\$54.00** |

*Typical online prices. Multi-packs often cost less per part.*

## Output
- **Startup splash:** `Distance Meter` for `1.5 s`, then clears the screen.
- **In range (BenchTwin simulation at `distance = 17 cm`):** LCD shows `Distance:` on line 1 and `17.3 cm` on line 2.
- **Object closer than `20.0 cm`:** Buzzer sounds at `1000 Hz`.
- **No object in range (`< 0` or `> 400 cm`):** LCD shows `Out of range` and buzzer stays off.

## Key Learnings
- How ultrasonic ranging works (time of flight).
- Generating a precise `10 µs` trigger pulse and using `pulseIn()` with a `30 ms` timeout.
- Converting time to distance using the speed of sound (`0.0343 cm/µs`).
- Handling out-of-range readings cleanly.

## Limitations and Next Improvement
The speed of sound changes with temperature, which slightly affects accuracy. Soft or angled surfaces can reflect poorly. A future version can average several readings and use a temperature sensor (see [Project 03](../03-temperature-display/README.md)) for compensation.

## Challenge Extensions
- [ ] Average 5 readings to reduce jitter
- [ ] Make the beep rate faster as the object gets closer
- [ ] Add temperature compensation using the DHT sensor from Project 03

## Folder Structure
```text
04-ultrasonic-distance/
├── BenchTwin Project 4 – project report.pdf
├── BenchTwin Project 4.step
├── benchtwin-project-4-schematic.svg
├── benchtwin-project-4.btw
├── benchtwin-project-4.glb
├── benchtwin-project-4.png
├── README.md
└── Wokwi/
    ├── code.ino
    ├── diagram.json
    ├── libraries.txt
    └── wokwi-project.txt
```
