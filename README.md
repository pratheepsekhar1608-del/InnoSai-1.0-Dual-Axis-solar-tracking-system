# InnoSai-1.0-Dual-Axis-solar-tracking-system
# SolarSync 360 — Time-Based Dual-Axis Automatic Solar Tracking System

A sensorless, weather-immune **Dual-Axis Solar Tracking System** powered by an **Arduino Uno** and a temperature-compensated **DS3231 Real-Time Clock (RTC)**[cite: 1, 3]. Developed for **24BSPH101 Engineering Physics** and showcased at **InnoSAI 1.0 (*Physics of Tomorrow*)**, Sri Sairam Engineering College[cite: 1, 8].

---

## Overview

Conventional fixed solar panels lose **25%–50%** of incident solar irradiance during morning and late-afternoon hours due to oblique incidence angles (**Lambert’s Cosine Law**: $I_{\text{effective}} = I_{\text{direct}} \cos\theta$)[cite: 1, 4]. While traditional student trackers use Light-Dependent Resistors (LDRs) to follow the sun, optical sensors suffer from **cloud hunting**, shadow/dust bias, and continuous motor current drain[cite: 1].

**SolarSync 360** eliminates optical sensors entirely[cite: 3, 4]. Instead, it calculates the sun's **Azimuth** (East–West) and **Elevation** (Horizon–Zenith) angles deterministically from exact real-time clock data, executing discrete updates with **PWM detachment** to maximize net usable energy[cite: 1, 4].

---

## Key Features

* **Weather-Immune Astronomical Tracking:** Replaces noisy LDR voltage dividers with a battery-backed **DS3231 RTC** ($\pm 2\text{ ppm}$ accuracy), preventing erratic movement during cloud cover or partial shading[cite: 1].
* **98%+ Actuator Power Reduction:** Because the sun moves only $2.5^\circ$ every 10 minutes ($\cos 2.5^\circ = 0.9990$), the system steps once every **10 minutes** and calls `servo.detach()` after positioning—holding the balanced solar panel mechanically with **zero idle holding current**[cite: 1, 4].
* **Isolated High-Current Servo Rail:** Powers both **MG996R metal-gear servos** from a dedicated external **5–6 V, 3 A** supply with a tied common ground, preventing stall-current brownouts on the Arduino Uno[cite: 1, 4].
* **Live I2C Telemetry & Night Stow Mode:** Displays real-time clock data and tracking angles on a **16×2 I2C LCD** (with optional **INA219** voltage/current sensing) and automatically parks facing East ($20^\circ$) after 18:00 for sunrise[cite: 1, 2].
* **30-Second Jury Demo Mode:** Includes an exhibition sweep mode that demonstrates a full Sunrise $\rightarrow$ Noon $\rightarrow$ Sunset dual-axis trajectory and nighttime East reset in ~30 seconds[cite: 2].

---

## Hardware & Bill of Materials (BOM)

| Component | Qty | Est. Cost (₹) | Role in System |
| :--- | :---: | :---: | :--- |
| **Arduino Uno R3 (ATmega328P)** | 1 | ₹550 | Executes solar trajectory math & PWM control |
| **DS3231 RTC Module (with CR2032)** | 1 | ₹220 | Precision I2C timekeeping (`0x68`) |
| **MG996R 180° Metal-Gear Servos** | 2 | ₹550 | Azimuth (East–West) & Elevation (Tilt) actuation |
| **6 V, 5 W Solar PV Panel** | 1 | ₹650 | DC power generation unit |
| **Regulated 5–6 V, 3 A DC Supply** | 1 | ₹450 | Dedicated external power supply for servos |
| **16×2 I2C LCD Display** | 1 | ₹220 | Displays live time & Azimuth/Elevation angles (`0x27`/`0x3F`) |
| **INA219 Sensor / Multimeter** *(Optional)* | 1 | ₹275 | Measures solar panel Voltage ($V$) & Current ($A$) (`0x40`) |
| **Pan-Tilt Frame, Breadboard & Wires** | 1 set | ₹850 | Mechanical gimbal mount & interconnections |
| **Estimated Total** | — | **₹3,765** | *Core electronics without commercial frame: ₹2,915*[cite: 1, 4] |

---

## Circuit Pin Mapping

All I2C peripherals share the Arduino Uno hardware I2C bus (**A4 / A5**) using unique hexadecimal addresses[cite: 2, 4]:

| Module / Component | Module Pin | Arduino Uno Pin | External Power / Notes |
| :--- | :--- | :--- | :--- |
| **DS3231 RTC** | `VCC` / `GND` | `5V` / `GND` | Battery-backed (`CR2032`) |
| **DS3231 RTC** | `SDA` / `SCL` | `A4` / `A5` | I2C Address: `0x68` |
| **16×2 I2C LCD** | `VCC` / `GND` | `5V` / `GND` | Auto-detected via `hd44780` library |
| **16×2 I2C LCD** | `SDA` / `SCL` | `A4` / `A5` | I2C Address: `0x27` or `0x3F` |
| **Azimuth Servo (Base)** | `Signal` (Orange) | `D9` (or `D10`) | `V+` $\rightarrow$ Ext `5–6V`, `GND` $\rightarrow$ Ext `GND` + Arduino `GND` |
| **Elevation Servo (Tilt)** | `Signal` (Orange) | `D10` (or `D9`) | `V+` $\rightarrow$ Ext `5–6V`, `GND` $\rightarrow$ Ext `GND` + Arduino `GND`[cite: 1, 2] |

> **Safety Note:** Never power MG996R servos from the Arduino `5V` pin (stall current reaches 2.5 A). Always connect the external power supply negative (`GND`) to the Arduino `GND` for a shared PWM signal reference[cite: 1, 2].

---

## Software Setup & Installation

### 1. Required Arduino Libraries
Install the following libraries via **Arduino IDE $\rightarrow$ Sketch $\rightarrow$ Include Library $\rightarrow$ Manage Libraries**:
* **RTClib** by Adafruit *(install `Adafruit BusIO` if prompted)*[cite: 2, 7]
* **hd44780** by Bill Perry *(for automatic I2C LCD address detection)*[cite: 2]
* **Adafruit INA219** by Adafruit *(optional, if using the INA219 power sensor)*[cite: 2]
* `Wire.h`, `Servo.h`, and `math.h` *(built into Arduino IDE)*[cite: 2]

### 2. Syncing the RTC Clock
1. Uncomment `rtc.adjust(DateTime(F(__DATE__), F(__TIME__)));` in `setup()` on your first upload to sync the DS3231 to your computer's clock[cite: 2].
2. Immediately **comment the line back out** and re-upload so future power cycles do not overwrite the live time[cite: 2].

### 3. Operating Modes
* **Field Tracking Mode:** Updates servo angles every **10 minutes** (`600000 ms`) between `06:00` and `18:00`, detaching PWM between intervals, and parks East at night[cite: 1, 2].
* **30-Second Exhibition Demo Mode:** Smoothly sweeps through Sunrise $\rightarrow$ Noon $\rightarrow$ Sunset (`Azimuth: 10°–170°`, `Elevation: 20°–85°`) and resets East in ~30 seconds for live demonstrations[cite: 2].

---

## Performance Summary (8-Hour Daylight Benchmark)

| Metric | Fixed Panel ($13^\circ$ S) | Conventional 4-LDR Tracker | SolarSync 360 (RTC) |
| :--- | :---: | :---: | :---: |
| **Gross Daily Energy Harvested** | 23.68 Wh | 30.32 Wh | **30.32 Wh** |
| **Actuator Parasitic Drain** | 0.00 Wh | ~2.40 Wh/day | **0.026 Wh/day** |
| **Net Daily Energy Yield** | 23.68 Wh | 27.92 Wh (+17.9%) | **30.29 Wh (+27.9%)** |
| **Behavior Under Cloud Cover** | Stable | Erratic servo hunting | **100% deterministic stability**[cite: 1, 3] |

---

## Repository Structure

```text
├── firmware/
│   ├── SolarSync360_RTC_Tracker.ino      # Main 10-minute RTC power-save tracking code
│   └── SolarSync360_30s_JuryDemo.ino     # 30-second Sunrise-to-Sunset exhibition demo
├── simulation/
│   └── solar_tracker_simulation.html     # Interactive 3D kinematic & cloud-immunity web sim
├── docs/
│   └── Time_Based_Dual_Axis_Solar_Tracker_Report.docx  # Full engineering project report
└── README.md
