import os, json, ssl
import paho.mqtt.client as mqtt
import requests

MQTT_BROKER = "localhost"
MQTT_PORT = 1883
MQTT_TOPIC = "#"

HTTP_URL = os.getenv("FORWARD_URL", "https://ntfy.sh/test_channel")

def on_message(client, userdata, msg):
    payload = msg.payload.decode(errors="ignore")
    data = {"topic": msg.topic, "message": payload}
    try:
        r = requests.post(HTTP_URL, json=data, timeout=5)
        print(f"[→] {msg.topic}: {r.status_code}")
    except Exception as e:
        print("Error:", e)

client = mqtt.Client()
client.on_message = on_message
client.connect(MQTT_BROKER, MQTT_PORT)
client.subscribe(MQTT_TOPIC)

print(f"Forwarding MQTT → {HTTP_URL}")
client.loop_forever()
