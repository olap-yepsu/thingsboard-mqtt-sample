import paho.mqtt.client as mqtt
import json
import time
import random

# ThingsBoard settings
THINGSBOARD_HOST = "localhost"   # change if remote
ACCESS_TOKEN = "QYYTO9HkPCWPji727F1Z"

# MQTT setup
client = mqtt.Client()
client.username_pw_set(ACCESS_TOKEN)

# Connect
client.connect(THINGSBOARD_HOST, 1883, 60)

# Send data loop
try:
    while True:
        temperature = round(random.uniform(25, 35), 2)

        payload = {
            "temperature": temperature
        }

        client.publish("v1/devices/me/telemetry", json.dumps(payload))

        print(f"Sent: {payload}")
        time.sleep(5)

except KeyboardInterrupt:
    print("Stopped by user")
    client.disconnect()