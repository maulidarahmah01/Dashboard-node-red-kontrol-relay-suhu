"""
Simulasi ESP32 untuk tugas Node-RED
NIM: 24100101199

Program ini berjalan di komputer sebagai pengganti ESP32 fisik.
- Mengirim suhu simulasi setiap 3 detik.
- Menerima perintah relay ON/OFF.
- Menerima nilai PWM 0-255.
- Mengirim status relay dan PWM kembali ke Node-RED.

Persiapan:
    python -m pip install paho-mqtt

Jalankan broker MQTT lokal (Mosquitto) di 127.0.0.1 port 1883,
lalu jalankan Node-RED dan file ini.
"""

import json
import random
import time
import threading
import paho.mqtt.client as mqtt

NIM = "24100101199"
BROKER = "127.0.0.1"
PORT = 1883

TOPIC_SUHU = f"iot/{NIM}/sensor/suhu"
TOPIC_RELAY = f"iot/{NIM}/aktuator/relay"
TOPIC_PWM = f"iot/{NIM}/aktuator/pwm"
TOPIC_STATUS_RELAY = f"iot/{NIM}/status/relay"
TOPIC_STATUS_PWM = f"iot/{NIM}/status/pwm"

relay_state = "OFF"
pwm_value = 0
running = True

def on_connect(client, userdata, flags, reason_code, properties=None):
    if reason_code == 0:
        print("Terhubung ke broker MQTT.")
        client.subscribe(TOPIC_RELAY)
        client.subscribe(TOPIC_PWM)
        print("Subscribe:", TOPIC_RELAY)
        print("Subscribe:", TOPIC_PWM)
    else:
        print("Gagal terhubung. Kode:", reason_code)

def on_message(client, userdata, msg):
    global relay_state, pwm_value

    payload = msg.payload.decode("utf-8").strip()
    print(f"Pesan diterima [{msg.topic}]: {payload}")

    if msg.topic == TOPIC_RELAY:
        command = payload.upper()
        if command in ("ON", "OFF"):
            relay_state = command
            client.publish(TOPIC_STATUS_RELAY, relay_state)
            print(f"Simulasi relay GPIO 26: {relay_state}")
        else:
            print("Perintah relay tidak valid. Gunakan ON atau OFF.")

    elif msg.topic == TOPIC_PWM:
        try:
            value = int(float(payload))
            value = max(0, min(255, value))
            pwm_value = value
            client.publish(TOPIC_STATUS_PWM, str(pwm_value))
            print(f"Simulasi PWM LED GPIO 2: {pwm_value}/255")
        except ValueError:
            print("Nilai PWM tidak valid.")

def main():
    global running

    # Callback API VERSION2 digunakan oleh paho-mqtt versi terbaru.
    client = mqtt.Client(
        mqtt.CallbackAPIVersion.VERSION2,
        client_id=f"python-simulator-{NIM}"
    )
    client.on_connect = on_connect
    client.on_message = on_message

    print(f"Menghubungkan ke MQTT {BROKER}:{PORT} ...")
    client.connect(BROKER, PORT, keepalive=60)
    client.loop_start()

    suhu = 28.0
    print("Simulasi berjalan. Tekan Ctrl+C untuk berhenti.")

    try:
        while running:
            suhu += random.uniform(-0.6, 0.6)
            suhu = max(24.0, min(35.0, suhu))
            payload = json.dumps({"suhu": round(suhu, 1)})
            client.publish(TOPIC_SUHU, payload)
            print(f"Kirim suhu: {payload}")
            time.sleep(3)

    except KeyboardInterrupt:
        print("\nSimulasi dihentikan.")
    finally:
        running = False
        client.loop_stop()
        client.disconnect()

if __name__ == "__main__":
    main()
