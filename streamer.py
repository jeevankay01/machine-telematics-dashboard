import paho.mqtt.client as mqtt
import time
import random
import json

# MQTT Configuration
BROKER = "localhost"
PORT = 1883
TOPIC = "sensors/data"

client = mqtt.Client()
client.connect(BROKER, PORT, 60)

print(f"Starting IoT data stream to {BROKER}:{PORT}/{TOPIC}...")

try:
    while True:
        data = {
            "temperature": round(random.uniform(20.0, 30.0), 2),
            "vibration": round(random.uniform(0.0, 5.0), 2),
            "timestamp": time.time()
        }
        client.publish(TOPIC, json.dumps(data))
        time.sleep(1)
except KeyboardInterrupt:
    print("Stopping stream.")
    client.disconnect()
