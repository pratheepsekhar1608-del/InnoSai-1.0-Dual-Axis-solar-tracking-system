# Contributing to SolarSync 360

Thank you for your interest in contributing to **SolarSync 360** — a sensorless, weather-immune **Time-Based Dual-Axis Automatic Solar Tracking System** powered by an **Arduino Uno** and **DS3231 Real-Time Clock (RTC)**[cite: 3].

Whether you are improving the astronomical trajectory math, refining the 30-second exhibition demo routines, upgrading the interactive 3D web simulation, or submitting field test logs, your contributions are welcome!

---

## Project Team

* **T. M. Pratheep Sekhar**
* **Nino Austin**
* **Sagar Ghaeloth**
* **Nidheesh**
* **Ritesh Raja**

---

## Repository Structure

Before making changes, please familiarize yourself with the project layout:

```text
├── firmware/
│   ├── SolarSync360_RTC_Tracker.ino      # Main 10-minute RTC power-save tracking firmware
│   └── SolarSync360_30s_JuryDemo.ino     # 30-second Sunrise-to-Sunset exhibition sweep demo
├── simulation/
│   └── solar_tracker_simulation.html     # Interactive 3D kinematic & cloud-immunity web sim
├── docs/
│   └── Time_Based_Dual_Axis_Solar_Tracker_Report.docx  # Full engineering project report
├── README.md
└── CONTRIBUTING.md
```[cite: 3]

---

## Ways to Contribute

1. **Firmware Enhancements (`firmware/`):**
   * Implementing full seasonal solar declination math (e.g., NOAA Solar Position Algorithm / SPA) using the DS3231 date registers[cite: 4, 6].
   * Improving PWM detachment (`servo.detach()`) routines, smooth ramping, or anti-tangle sweep logic for continuous-rotation / 180° servos.
   * Adding optional telemetry support (e.g., INA219 voltage/current logging or SD card data export)[cite: 3, 5, 6].
2. **Interactive Simulation (`simulation/`):**
   * Enhancing the single-file HTML5/Canvas simulation (`solar_tracker_simulation.html`) while maintaining zero external build dependencies and clean responsive rendering.
   * Adding configurable latitude/longitude presets or exportable CSV benchmark logs.
3. **Hardware & Mechanical Documentation (`docs/`, `README.md`):**
   * Submitting CAD/STL files for balanced pan-tilt gimbal mounts (Center-of-Gravity pivot alignment)[cite: 3, 4].
   * Sharing real-world outdoor comparative test readings (Fixed Panel vs. SolarSync 360)[cite: 4].

---

## Development Setup

### Firmware (Arduino IDE)
Install the following required libraries via **Arduino IDE → Sketch → Include Library → Manage Libraries**:
* **RTClib** by Adafruit *(install `Adafruit BusIO` if prompted)*[cite: 3, 5, 8]
* **hd44780** by Bill Perry *(for automatic `0x27` / `0x3F` I2C LCD address detection)*[cite: 3, 5]
* **Adafruit INA219** by Adafruit *(optional, for live voltage and current telemetry)*[cite: 3, 5]
* `Wire.h`, `Servo.h`, and `math.h` *(built into Arduino IDE)*[cite: 3]

### Simulation
* Open `simulation/solar_tracker_simulation.html` directly in any modern desktop or mobile web browser (Chrome, Edge, Firefox, Safari)—no bundler or local server setup is required.

---

## Hardware & Safety Guidelines for Contributors

If you are modifying pin mappings or motor control logic, please adhere to the project's hardware standards:

* **Shared I2C Bus (`A4` / `A5`):** Keep all I2C peripherals on `A4` (`SDA`) and `A5` (`SCL`) without address conflicts[cite: 3, 5]:
  * DS3231 RTC: `0x68`[cite: 3, 5, 6]
  * 16×2 I2C LCD: `0x27` or `0x3F`[cite: 3, 5, 6]
  * INA219 Power Sensor *(optional)*: `0x40`[cite: 3, 5, 6]
* **Default PWM Pins:** Keep Azimuth and Elevation servo definitions clearly documented at the top of each `.ino` sketch (`D9` and `D10`)[cite: 3, 5].
* **External Power & Common Ground:** Never write code or documentation suggesting that MG996R servos be powered from the Arduino `5V` pin. Always specify an isolated **5–6 V, 3 A** external supply with a **tied common ground** to Arduino `GND`[cite: 3, 5].
* **Mechanical Angle Constraints:** Always wrap servo commands in `constrain()` (e.g., Azimuth `20°–160°`, Elevation `20°–85°`) to prevent mechanical binding on pan-tilt brackets[cite: 3, 4, 5].

---

## Submitting Changes (Pull Request Workflow)

1. **Fork** the repository and create a descriptive feature branch:
   ```bash
   git checkout -b feature/noaa-solar-declination
