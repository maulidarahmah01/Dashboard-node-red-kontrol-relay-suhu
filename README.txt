PANDUAN SIMULASI NODE-RED - NIM 24100101199

ISI FOLDER
1. flow_node_red.json : flow untuk diimpor ke Node-RED.
2. simulasi_esp32.py  : Python sebagai pengganti ESP32 fisik.
3. README.txt         : panduan ini.

KONSEP
Python mengirim suhu simulasi setiap 3 detik melalui MQTT.
Dashboard Node-RED menampilkan suhu, mengirim ON/OFF relay, dan
mengirim nilai PWM 0-255. Python menerima kedua perintah tersebut
dan mencetak status simulasi di terminal.

PENTING
Tugas dosen menyebut node mqtt in, ui_gauge, ui_switch, dan ui_slider.
Flow ini memakai node-node tersebut. Dashboard menggunakan paket
node-red-dashboard (versi klasik), bukan FlowFuse Dashboard.

LANGKAH PERSIAPAN
1. Pastikan Node.js dan Node-RED sudah terpasang.
2. Pasang Mosquitto MQTT Broker di komputer.
3. Jalankan Mosquitto pada port 1883.
   Broker pada flow dan Python disetel ke 127.0.0.1:1883.
4. Buka terminal pada folder user/.node-red, lalu jalankan:
   npm install node-red-dashboard
5. Jalankan Node-RED.

LANGKAH IMPORT FLOW
1. Buka editor Node-RED, biasanya http://localhost:1880
2. Klik menu (☰) > Import.
3. Pilih file flow_node_red.json.
4. Klik Import, lalu Deploy.
5. Buka dashboard: http://localhost:1880/ui

LANGKAH MENJALANKAN PYTHON
1. Pastikan Python sudah terpasang.
2. Instal pustaka MQTT:
   python -m pip install paho-mqtt
3. Jalankan:
   python simulasi_esp32.py
4. Pastikan terminal menampilkan koneksi MQTT dan suhu yang dikirim.

PENGUJIAN
1. Gauge suhu harus menerima pembaruan setiap 3 detik.
2. Geser switch Relay GPIO 26 ke ON dan OFF.
   Terminal Python harus menampilkan status relay.
3. Geser slider PWM ke angka 0 sampai 255.
   Terminal Python harus menampilkan nilai PWM.
4. Screenshot dashboard dan terminal sebagai bukti simulasi.
5. Rekam video maksimal 60 detik yang memperlihatkan ketiga fitur.

CATATAN
- NIM sudah dimasukkan ke seluruh topik MQTT.
- Flow dan Python memakai broker lokal 127.0.0.1.
- Jalankan broker, Node-RED, dan Python pada komputer yang sama.
- Ini simulasi perangkat melalui Python; tidak mengendalikan GPIO fisik.
- Jika dosen meminta kode .ino ESP32 sungguhan, tanyakan apakah file
  Python simulasi ini diterima karena instruksi tugas menyebut ESP32/python.
