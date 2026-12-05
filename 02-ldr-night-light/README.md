# 02 - LDR Automatic Night Light

![Platform](https://img.shields.io/badge/Platform-Arduino%20Uno-blue)
![Simulator](https://img.shields.io/badge/Simulator-Wokwi-green)
![Level](https://img.shields.io/badge/Level-Basic-brightgreen)

## Aim
To automatically turn an LED on in darkness and off in bright light using an LDR (light dependent resistor) and the Arduino ADC.

## Components
| Component | Quantity | Purpose |
|-----------|----------|---------|
| Arduino Uno | 1 | Microcontroller |
| LDR sensor module | 1 | Light sensing (analog output) |
| LED | 1 | Night light output |
| 330 Ω resistor | 1 | Limits LED current |
| Jumper wires | As needed | Connections |

## System Architecture

### Block Diagram
```
 ┌────────────┐     ┌──────────────┐     ┌───────────────┐     ┌──────────┐
 │  LDR       │     │ Arduino ADC  │     │ Threshold     │     │  LED     │
 │  Sensor    ├────►│ (A0, 10-bit) ├────►│ Logic with    ├────►│ (Pin 9)  │
 │            │     │ 0 - 1023     │     │ Hysteresis    │     │ via 330Ω │
 └────────────┘     └──────────────┘     └───────────────┘     └──────────┘
   Light level        Digital value        ON / OFF decision     Output
```

### Pin Map
| Arduino Pin | Connected To | Mode |
|-------------|--------------|------|
| A0 | LDR module AO | ANALOG INPUT |
| 9 | LED via 330 Ω | OUTPUT |
| 5V | LDR module VCC | Power |
| GND | LDR module GND, LED cathode | Ground |

### Software Flow
```
   START -> setup(): LED pin OUTPUT, Serial begin
              |
              v
   loop(): read A0 (raw, 0-1023)
              |
              v
   level > DARK_LEVEL  ? --YES--> LED ON
              | NO
              v
   level < LIGHT_LEVEL ? --YES--> LED OFF
              | NO
              v
   keep previous state (hysteresis band)
              |
              v
   print to Serial, delay 200 ms, repeat
```

## Code
See [`code.ino`](code.ino).

## Working
1. The LDR changes its resistance with light, so the module outputs a varying voltage on AO.
2. The Arduino ADC converts this voltage into a number from 0 to 1023.
3. If the value crosses `DARK_LEVEL`, the LED turns ON. If it falls below `LIGHT_LEVEL`, the LED turns OFF.
4. Between the two thresholds the LED keeps its previous state, which prevents flickering (hysteresis).

## Simulation
- Wokwi project: `<paste your Wokwi link here>`
- Circuit screenshot: `circuit.png`

## Output
- Low light: LED ON.
- Bright light: LED OFF.
- Serial Monitor prints the raw LDR value and LED state.

## Key Learnings
- How a voltage divider converts resistance change into a voltage.
- Arduino ADC: `analogRead()`, 10-bit resolution (0-1023).
- Thresholding and hysteresis to avoid flicker.
- Calibrating a sensor using the Serial Monitor.

## Limitations and Next Improvement
The LED is simply ON or OFF. A future version can use PWM (`analogWrite`) to fade brightness smoothly with ambient light.

## Challenge Extensions
- [ ] Use `analogWrite()` to dim the LED smoothly
- [ ] Add a push button to override auto mode
- [ ] Add a buzzer that beeps when it gets dark

## Folder Structure
```
02-ldr-night-light/
├── diagram.json
├── code.ino
├── circuit.png
└── README.md
```

## Simulation

[![Run on Wokwi](https://img.shields.io/badge/▶%20Run%20Live%20on-Wokwi-brightgreen?style=for-the-badge)](https://wokwi.com/projects/482539137928483841)

Click the button above to open and run the circuit live in your browser.

[![Circuit](circuit.png)](https://wokwi.com/projects/482539137928483841)
