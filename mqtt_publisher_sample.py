import paho.mqtt.client as mqtt
import json
import time
import random

# ThingsBoard settings
THINGSBOARD_HOST = "thigsboard-host-url"
ACCESS_TOKEN = "device-code-here"

# MQTT setup
client = mqtt.Client()
client.username_pw_set(ACCESS_TOKEN)

# Connect
client.connect(THINGSBOARD_HOST, 1883, 60)

# Send data loop
try:
    while True:

        # Simulated sensor values
        temperature = round(random.uniform(25, 26), 2)
        humidity = round(random.uniform(45, 65), 2)
        lux = round(random.uniform(100, 800), 2)

        # JSON payload
        payload = {
            "temperature": temperature,
            "humidity": humidity,
            "lux": lux
        }

        # Publish telemetry
        client.publish(
            "v1/devices/me/telemetry",
            json.dumps(payload)
        )

        print(f"Sent: {payload}")

        time.sleep(5)

except KeyboardInterrupt:
    print("Stopped by user")
    client.disconnect()