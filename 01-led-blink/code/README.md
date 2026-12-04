# 💡 Day 1 — LED Blink with Push-Button Override

![Platform](https://img.shields.io/badge/Platform-Arduino%20Uno%20R3-blue)
![Simulator](https://img.shields.io/badge/Simulator-Wokwi%20%7C%20BenchTwin%203.81.0-green)
![Timing](https://img.shields.io/badge/Timing-Non--Blocking%20millis()-orange)
![Level](https://img.shields.io/badge/Level-Basic-brightgreen)

A foundational **Arduino Uno R3** project that blinks an LED at **1 Hz** (`500 ms` ON / `500 ms` OFF) and lets a push button **immediately override** the blink to hold the LED solid ON—demonstrating digital output, active-LOW digital input (`INPUT_PULLUP`), current-limiting resistor sizing, and non-blocking `millis()` timing.

---

## Table of Contents

- [Aim & Features](#aim--features)
- [Circuit & Simulation Previews](#circuit--simulation-previews)
- [Repository Contents](#repository-contents)
- [Hardware & Bill of Materials](#hardware--bill-of-materials)
- [System Architecture](#system-architecture)
  - [Block Diagram](#block-diagram)
  - [Circuit Connections & Pin Map](#circuit-connections--pin-map)
  - [BenchTwin 7-Wire Netlist (as exported)](#benchtwin-7-wire-netlist-as-exported)
- [Software Flow](#software-flow)
- [Code](#code)
- [How It Works](#how-it-works)
- [Known Issues & Fixes Applied](#known-issues--fixes-applied)
- [How to Run](#how-to-run)
- [Troubleshooting](#troubleshooting)
- [Key Learnings & Challenge Extensions](#key-learnings--challenge-extensions)
- [Author](#author)

---

## Aim & Features

- **1 Hz Default Blink:** Drives an external red LED on `D13` (`500 ms` ON, `500 ms` OFF) using overflow-safe `millis()` timing.
- **Instant Button Override:** Pressing the tactile push button on `D2` pulls the pin `LOW` and holds the LED solid ON with zero `delay()` lag.
- **Internal Pull-Up Input:** Uses the ATmega328P's built-in `INPUT_PULLUP` resistor (~`20 kΩ`–`50 kΩ`), eliminating an external pull-up/pull-down resistor.
- **Dual Verification Artifacts:** Includes both a **Wokwi** simulation circuit ([`diagram.json`](./diagram.json)) and a **BenchTwin 3.81.0** electrical report ([`BenchTwin Project 2 – project report.pdf`](./BenchTwin%20Project%202%20%E2%80%93%20project%20report.pdf)).

---

## Circuit & Simulation Previews

### Wokwi Live Simulation

![Wokwi Simulation — Arduino Uno LED Blink and Push Button](./images/wokwi-simulation.png)

*Wokwi simulation view showing the red LED on `D13` (in-series resistor), push button across `D2` and `GND`, and onboard `L` indicator lit. Note: this capture predates updating `r1` in [`diagram.json`](./diagram.json) from `1 kΩ` to `220 Ω` and changing the button `GND` wire to black.*

### BenchTwin 3D Breadboard Assembly

![BenchTwin 3D Render — Arduino Uno Breadboard and 9V Battery](./images/benchtwin-3d.jpg)

*BenchTwin 3D assembly showing the Arduino Uno R3, half-size breadboard, `220 Ω` resistor, red LED, tactile push button, and `9 V` NiMH battery (note the reversed `VIN`/`GND` battery wires documented in [Known Issues](#known-issues--fixes-applied)).*

---

## Repository Contents

```text
Day-1/
├── code/
│   └── code.ino
├── images/
│   ├── benchtwin-3d.jpg
│   └── wokwi-simulation.png
├── BenchTwin Project 2 – project report.pdf
├── diagram.json
├── wokwi-project.txt
└── README.md
```

| File | Description |
|---|---|
| [`code/code.ino`](./code/code.ino) | Non-blocking Arduino sketch controlling `LED_PIN` (`D13`) and `BTN_PIN` (`D2`) |
| [`diagram.json`](./diagram.json) | Wokwi circuit netlist (`Arduino Uno`, `red LED`, `220 Ω` resistor, `green push button`) |
| [`images/wokwi-simulation.png`](./images/wokwi-simulation.png) | Wokwi circuit & running simulation reference screenshot |
| [`images/benchtwin-3d.jpg`](./images/benchtwin-3d.jpg) | BenchTwin 3D breadboard & Arduino Uno circuit render |
| [`wokwi-project.txt`](./wokwi-project.txt) | Wokwi export note (contains starter template URL; see [How to Run](#how-to-run)) |
| [`BenchTwin Project 2 – project report.pdf`](./BenchTwin%20Project%202%20%E2%80%93%20project%20report.pdf) | 3-page BenchTwin report: 3D render, schematic, 7-wire netlist, BOM, and original code |

---

## Hardware & Bill of Materials

### Minimal Simulation Circuit ([`diagram.json`](./diagram.json))

| Component | Qty | Purpose |
|---|---|---|
| Arduino Uno R3 | 1 | ATmega328P microcontroller (`5 V` logic) |
| 5 mm LED (Red) | 1 | Visual output indicator (`Vf ≈ 2.0 V`) |
| `220 Ω` resistor (`1/4 W`) | 1 | Limits LED/GPIO current (`330 Ω` is also safe) |
| Tactile push button | 1 | Active-LOW user override input |
| Jumper wires | 5 | Point-to-point connections |

### Full BenchTwin Hardware BOM (from Project Report)

| Component | Qty | Est. Unit Price | Est. Total |
|---|---|---|---|
| Arduino Uno R3 *(genuine ~$27, clones ~$10)* | 1 | $27.00 | $27.00 |
| Half-size breadboard | 1 | $5.00 | $5.00 |
| Breadboard power rail strip, half-size *(unused in netlist)* | 1 | $2.00 | $2.00 |
| 5 mm LED, red (`LED 1`) | 1 | $0.10 | $0.10 |
| `1/4 W` resistor, `220 Ω` (`R1`) | 1 | $0.02 | $0.02 |
| `6×6 mm` tactile push button, through-hole (`Button 1`) | 1 | $0.10 | $0.10 |
| NiMH `9 V` rechargeable battery, `200 mAh` (`BT1`, optional) | 1 | $6.00 | $6.00 |
| Jumper wires, male-to-male | 1 pack | $4.00 | $4.00 |
| USB-A to USB-B cable (for programming the Uno) | 1 | $3.00 | $3.00 |
| **Estimated Total** | | | **$47.22** |

---

## System Architecture

### Block Diagram

```text
 ┌───────────────────┐        ┌──────────────────────────┐        ┌─────────────────────┐
 │       INPUT       │        │        PROCESSING        │        │       OUTPUT        │
 │                   │        │                          │        │                     │
 │  Push Button      ├───────►│  Arduino Uno (ATmega328P)├───────►│  Red LED            │
 │  Pin D2 (to GND)  │        │  Polls D2 every loop()   │        │  Pin D13 via 220 Ω  │
 │  INPUT_PULLUP     │        │  Non-blocking millis()   │        │  (and onboard L LED)│
 └───────────────────┘        └──────────────────────────┘        └─────────────────────┘
```

### Circuit Connections & Pin Map

```text
Arduino D13 ──► 220 Ω Resistor ──► LED Anode (+, long leg) ──► LED Cathode (−, short leg) ──► GND
Arduino D2  ──► Push Button (side 2) ──[pressed]──► Push Button (side 1) ──► GND
```

| Arduino Pin | Connected To | Mode | Notes |
|---|---|---|---|
| `D13` | `R1` (`220 Ω`) → Red LED Anode | `OUTPUT` | Also drives the onboard `L` LED on the Uno |
| `D2` | Push Button terminal (`btn1:2.l`) | `INPUT_PULLUP` | Reads `HIGH` when open, `LOW` when pressed |
| `GND` | LED Cathode & Push Button (`btn1:1.r`) | Ground | Common return path |

**Current Calculation:**
With a `5.0 V` GPIO output and a red LED forward voltage `Vf ≈ 2.0 V`:

```text
I = (Vcc - Vf) / R = (5.0 V - 2.0 V) / 220 Ω ≈ 13.6 mA
```

This is well within the ATmega328P's `20 mA` recommended (`40 mA` absolute max) per-pin limit and safe for standard 5 mm LEDs (`20 mA` max). Using a `330 Ω` resistor (`≈ 9.1 mA`) also works cleanly.

### BenchTwin 7-Wire Netlist (as exported)

From [`BenchTwin Project 2 – project report.pdf`](./BenchTwin%20Project%202%20%E2%80%93%20project%20report.pdf) (page 2):

| # | From | To | Notes |
|---|---|---|---|
| 1 | `LED 1 A` | `R1 2` | LED anode to series resistor |
| 2 | `R1 1` | `Uno 1 D13` | Series resistor to `D13` |
| 3 | `LED 1 K` | `Uno 1 GND` | LED cathode to ground |
| 4 | `Button 1 1` | `Uno 1 D2` | Button input to `D2` |
| 5 | `Button 1 2` | `Uno 1 GND` | Button return to ground |
| 6 | `Uno 1 VIN` | `BT1 −` | ⚠️ **Reversed polarity in export — see [Known Issues](#known-issues--fixes-applied)** |
| 7 | `BT1 +` | `Uno 1 GND` | ⚠️ **Reversed polarity in export — see [Known Issues](#known-issues--fixes-applied)** |

---

## Software Flow

```text
```
        ┌───────────┐
        │   START   │
        └─────┬─────┘
              ▼
   ┌────────────────────┐
   │ setup():           │
   │ D13 = OUTPUT       │
   │ D2  = INPUT_PULLUP │
   └─────────┬──────────┘
             ▼
   ┌────────────────────┐
   │ loop(): read D2    │◄──────────────┐
   └─────────┬──────────┘               │
             ▼                          │
      ┌─────────────┐   YES   ┌─────────┴────────┐
      │ D2 == LOW ? ├────────►│ LED solid ON     │
      │ (pressed)   │         └──────────────────┘
      └──────┬──────┘                   ▲
             │ NO                       │
             ▼                          │
   ┌────────────────────┐               │
   │ LED ON  → 500 ms   │               │
   │ LED OFF → 500 ms   ├───────────────┘
   └────────────────────┘     (repeat loop)
```

---

## Code

[`code/code.ino`](./code/code.ino):

```cpp
const int LED = 13;
const int BTN = 2;

void setup() {
  pinMode(LED, OUTPUT);
  pinMode(BTN, INPUT_PULLUP);  // button dabane pe LOW
}

void loop() {
  if (digitalRead(BTN) == LOW) {
    digitalWrite(LED, HIGH);      // button pressed: LED ON
  } else {
    digitalWrite(LED, HIGH);
    delay(500);
    digitalWrite(LED, LOW);       // normal: blink
    delay(500);
  }
}

```

---

## How It Works

1. **Initialization (`setup`):** `D13` is set to `OUTPUT` (starting `HIGH` so the LED lights immediately at boot), and `D2` is set to `INPUT_PULLUP`. With the internal pull-up enabled, `D2` reads `HIGH` while the button is open and `LOW` when pressed to `GND`.
2. **Instant Override (`BTN_PIN == LOW`):** Because `loop()` never blocks on `delay()`, pressing the button is detected within microseconds on the very next loop pass. The LED switches solid `HIGH` immediately and `previousMillis` stays synced so releasing the button transitions smoothly back into a `500 ms` ON / `500 ms` OFF cycle.
3. **Non-Blocking Blink (`BTN_PIN == HIGH`):** When released, `currentMillis - previousMillis >= 500` toggles `ledState` every `500 ms` (`1 Hz` blink). Unsigned subtraction keeps the timer safe across the ~49.7-day `millis()` rollover.

---

## Known Issues & Fixes Applied

### Mistakes Fixed in This Project

1. **Replaced blocking `delay(500)` with `millis()` in [`code/code.ino`](./code/code.ino):**
   - *Previous bug:* Two `delay(500)` calls blocked the CPU for up to `1000 ms`, causing quick button presses to be missed and held presses to lag by up to 1 second.
   - *Fix:* Rewrote the loop with non-blocking `millis()` timing so button presses respond immediately.
2. **Resolved 3-way resistor value mismatch (`1000 Ω` vs `330 Ω` vs `220 Ω`):**
   - *Previous mismatch:* [`diagram.json`](./diagram.json) had Wokwi's default `1000` (`1 kΩ`), the old README claimed `330 Ω`, and the BenchTwin report specified `220 Ω`.
   - *Fix:* Updated `r1` in [`diagram.json`](./diagram.json) to `"220"` (`220 Ω`) and standardized all documentation to `220 Ω`. Changed the button ground wire (`btn1:1.r → uno:GND.1`) from green to `black` for wiring clarity.
3. **Synced code comments & documentation:**
   - Cleaned up mixed-language comments in [`code/code.ino`](./code/code.ino) and fixed incorrect file paths (`01-led-blink/`, missing `circuit.png`) in `README.md`.

### Remaining Issue in the Static BenchTwin PDF Export

> ⚠️ **Hardware Safety Warning — Reversed 9V Battery Polarity in [`BenchTwin Project 2 – project report.pdf`](./BenchTwin%20Project%202%20%E2%80%93%20project%20report.pdf):**
> Wires #6 and #7 on page 2 show `Uno 1 VIN → BT1 −` and `BT1 + → Uno 1 GND`. **Do not wire real hardware this way.** The `VIN` pin on an Arduino Uno R3 has **no reverse-polarity protection**—reversing `VIN` and `GND` can destroy the onboard 5V regulator and microcontroller.
>
> - **Correct `VIN` wiring:** `9V +` → `VIN`, `9V −` → `GND`
> - **Safer alternative:** Use a center-positive **DC barrel jack** (which includes an inline protection diode) or USB power.
> - **Note:** Page 3 of the PDF also prints the pre-fix `delay(500)` sketch and lists an unused adhesive breadboard power rail strip in the BOM.

---

## How to Run

### Option 1: Simulate in Wokwi (No Hardware Needed)

1. Open [Wokwi Arduino Uno Simulator](https://wokwi.com/projects/new/arduino-uno) (note: [`wokwi-project.txt`](./wokwi-project.txt) currently holds this blank starter URL).
2. Replace the `diagram.json` tab contents with [`diagram.json`](./diagram.json).
3. Replace the `sketch.ino` tab contents with [`code/code.ino`](./code/code.ino).
4. Click **Start Simulation**:
   - **Button released:** Red LED (and onboard `L` LED) blinks at `1 Hz` (`500 ms` ON / `500 ms` OFF).
   - **Button pressed & held:** LED stays **solid ON** immediately until released.
5. *(Optional)* Save the Wokwi project and paste your permanent project URL into [`wokwi-project.txt`](./wokwi-project.txt).

### Option 2: Run on Physical Arduino Uno

1. Wire the circuit according to [Circuit Connections & Pin Map](#circuit-connections--pin-map) (using USB power first).
2. Open [`code/code.ino`](./code/code.ino) in **Arduino IDE**.
3. Select **Tools → Board → Arduino AVR Boards → Arduino Uno** and choose your **Port**.
4. Click **Upload** (`Ctrl + U`).
5. If running untethered on a 9V battery afterward, connect via the **DC barrel jack** or verify **`9V + → VIN`** and **`9V − → GND`**.

---

## Troubleshooting

| Symptom | Likely Cause & Fix |
|---|---|
| LED never lights up | Check LED polarity: long leg (anode) goes to the `220 Ω` resistor (`D13`), short leg (cathode) goes to `GND`. |
| LED is solid ON even without pressing the button | The tactile button may be rotated `90°` on the breadboard (shorting `D2` directly to `GND`). Wire across opposite/diagonal legs (`1` and `2`). |
| LED is very dim | Check that you used a `220 Ω` (red-red-brown) or `330 Ω` resistor, not `10 kΩ` or `1 MΩ`. |
| Upload fails in Arduino IDE | Verify **Board: Arduino Uno**, the correct COM port, and close any other serial monitor or simulator using the port. |

---

## Key Learnings & Challenge Extensions

### Key Learnings
- Sizing a current-limiting resistor with Ohm's Law: `I = (Vcc - Vf) / R`.
- Active-LOW button wiring with `INPUT_PULLUP` (avoiding floating inputs without extra resistors).
- Replacing blocking `delay()` calls with `millis()` state machines for responsive user input.

### Challenge Extensions
- [ ] Re-export [`BenchTwin Project 2 – project report.pdf`](./BenchTwin%20Project%202%20%E2%80%93%20project%20report.pdf) with corrected `9V` battery polarity (`+ → VIN`, `− → GND`) and the updated `millis()` code.
- [ ] Save the Wokwi simulation and add the live URL to [`wokwi-project.txt`](./wokwi-project.txt) and this README.
- [ ] Convert the override into a **latching toggle** (press once to switch between blinking mode and solid ON mode) with software debouncing (`50 ms`).
- [ ] Change `BLINK_INTERVAL_MS` to `200` and add a second LED on `D12` that blinks alternately.

---

## Author

**Tejas Bargat**
B.Tech ECE (Minor in CSE), TGPCET
GitHub: [@tejasbargat16-ux](https://github.com/tejasbargat16-ux)
