FROM eclipse-mosquitto:2

RUN apt update && apt install -y python3 python3-pip && pip3 install paho-mqtt requests

COPY mosquitto.conf /mosquitto/config/mosquitto.conf
COPY bridge.py /bridge.py

EXPOSE 1883

CMD ["/bin/sh", "-c", "mosquitto -c /mosquitto/config/mosquitto.conf & python3 /bridge.py"]
