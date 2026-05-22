# Real-Time IoT Machine Telematics Dashboard


<img width="335" height="500" alt="Screenshot 2026-05-22 at 4 54 14 PM" src="https://github.com/user-attachments/assets/681f5f78-59fb-4d45-b86e-ffcb044915c3" />

<img width="335" height="500" alt="Screenshot 2026-05-22 at 4 56 48 PM" src="https://github.com/user-attachments/assets/a08941e9-9ba8-4648-884e-c99c036a1753" />



🚨 Real-Time Anomaly Detection Logic

The dashboard includes an automated edge-processing layer that continuously evaluates machine health based on live vibration telemetry. Data packets are routed through a logic gate switch that dynamically updates the system status using the following operational thresholds:

| Vibration Telemetry ($g$) | System Status | Dashboard Output | Action Taken |
| :--- | :--- | :--- | :--- |
| **$\le$ 4.0** | `NOMINAL` | ✅ Nominal (Normal) | None (System Healthy) |
| **> 4.0** | `CRITICAL` | 🚨 CRITICAL: High Vibration Anomaly! | Visual Alert Triggered |

### Data Flow Pipeline
1. **`function 2`** isolates the raw vibration numerical value.
2. The **Conditional Switch Node** splits the flow based on the $4.0g$ threshold.
3. **Change Nodes** dynamically rewrite the string payload based on which threshold rule fires.
4. A single UI element renders the updated status dynamically in place without cluttering the screen.




A zero-cost, lightweight virtual IoT streaming pipeline that captures simulated machine telemetrics (Temperature and Vibration data) over MQTT and visualizes them on a live web dashboard.

## Architecture Flow
[MQTT Broker] ──> [Node-RED Parser] ──> [JavaScript Extractors] ──> [UI Dashboard]

## Components Used
* **Python**: Telemetry simulation streaming mock data strings over network sockets.
* **Mosquitto (MQTT)**: Lightweight broker handling local publish/subscribe data packets.
* **Node-RED**: Flow-based visual backend orchestration engine.
* **Node-RED Dashboard**: UI presentation layer displaying real-time gauges and charts.





## 🔀 System Data Flow Architecture

Below is the backend visualization pipeline built inside the Node-RED orchestration engine, detailing how telemetry moves from ingestion to visual presentation and edge analytics:

<img width="882" height="289" alt="Screenshot 2026-05-22 at 5 00 57 PM" src="https://github.com/user-attachments/assets/c815be2c-e704-4064-8895-10c36589904c" />

### Architectural Breakdown

The pipeline processes incoming telemetry packets through four sequential edge stages:

1. **Ingestion & Serialization (`MQTT Input` ──> `JSON Parser`)**
   * The MQTT listener captures real-time machine data packets over local network sockets.
   * The JSON node automatically serializes the raw incoming string into an expandable structured JavaScript object map so individual attributes can be evaluated.

2. **Stream Throttling (`limit 1 msg/5s`)**
   * To prevent dashboard lag and eliminate visual noise on the time-series charts, a rate-limiting delay node drops intermediate bursts.
   * It enforces a strict, accurate sample window of exactly **1 packet every 5 seconds**.

3. **Parallel Metric Extraction (`function 1` & `function 2`)**
   * **Function 1 (Temperature):** Isolates the surface-level `.temperature` number and passes it directly to the dashboard **Gauge Dial**.
   * **Function 2 (Vibration):** Isolates the `.vibration` metric, sending it to the **History Line Chart** while simultaneously split-routing it to the analytics engine.

4. **Edge Anomaly Detection Logic (`switch` ──> `change` ──> `UI Status`)**
   * The conditional **Switch Node** splits data packets based on machine health boundaries:
     * Values **$> 4.0$** exit the top port (Critical).
     * Values **$\le 4.0$** exit the bottom port (Nominal).
   * **Twin Change Nodes** intercept the raw data numbers and dynamically rewrite `msg.payload` into hardcoded status strings (`🚨 CRITICAL` vs. `✅ Nominal`).
   * Both paths funnel into the **same single UI text element**, dynamically toggling a single status row on the screen without cluttering the screen layout.

## How to Run Locally
1. Clone the repository.
2. Start your local Mosquitto MQTT broker.
3. Run the Python simulator script: `python simulator.py`
4. Import `node_red_flow.json` into your local Node-RED instance and hit **Deploy**.
5. View the dashboard live at `http://127.0.0.1:1880/ui`.
