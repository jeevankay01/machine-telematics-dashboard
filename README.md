# Real-Time IoT Machine Telematics Dashboard

A zero-cost, lightweight virtual IoT streaming pipeline that captures simulated machine telemetrics (Temperature and Vibration data) over MQTT and visualizes them on a live web dashboard.

## Architecture Flow
[MQTT Broker] ──> [Node-RED Parser] ──> [JavaScript Extractors] ──> [UI Dashboard]

## Components Used
* **Python**: Telemetry simulation streaming mock data strings over network sockets.
* **Mosquitto (MQTT)**: Lightweight broker handling local publish/subscribe data packets.
* **Node-RED**: Flow-based visual backend orchestration engine.
* **Node-RED Dashboard**: UI presentation layer displaying real-time gauges and charts.

## How to Run Locally
1. Clone the repository.
2. Start your local Mosquitto MQTT broker.
3. Run the Python simulator script: `python simulator.py`
4. Import `node_red_flow.json` into your local Node-RED instance and hit **Deploy**.
5. View the dashboard live at `http://127.0.0.1:1880/ui`.