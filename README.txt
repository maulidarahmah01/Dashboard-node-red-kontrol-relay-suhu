# PANDUAN SIMULASI NODE-RED
**Maulida Rahmah**
**NIM: 24100101199**

## 1. Isi Folder

Di dalam folder proyek ini terdapat beberapa file, yaitu:

1. `flow_node_red.json` : File flow yang digunakan untuk menjalankan sistem di Node-RED.
2. `simulasi_esp32.py` : Program Python untuk menggantikan ESP32 dalam simulasi.
3. `README.txt` : File yang berisi panduan penggunaan proyek.

## 2. Gambaran Proyek

Proyek ini dibuat untuk melakukan simulasi kontrol relay dan monitoring suhu menggunakan Node-RED.

Pada proyek ini, Python digunakan sebagai pengganti ESP32. Program Python akan mengirimkan data suhu secara otomatis setiap 3 detik melalui MQTT.

Dashboard Node-RED memiliki beberapa fitur, yaitu:
- Gauge untuk melihat suhu.
- Switch untuk mengatur Relay GPIO 26 menjadi ON atau OFF.
- Slider untuk mengatur nilai PWM LED GPIO 2 dari 0 sampai 255.

Perintah yang diberikan melalui Dashboard akan diterima oleh Python dan ditampilkan pada terminal.

## 3. Persiapan

Sebelum menjalankan proyek, pastikan sudah tersedia:

1. Node.js dan Node-RED.
2. Mosquitto MQTT Broker.
3. Python.
4. Koneksi MQTT menggunakan port `1883`.

Broker yang digunakan pada proyek ini adalah:

- Host: `127.0.0.1`
- Port: `1883`

Untuk memasang Dashboard Node-RED, buka terminal pada folder `.node-red`, kemudian jalankan perintah:

`npm install node-red-dashboard`

## 4. Cara Import Flow

1. Jalankan Node-RED.
2. Buka browser dan masuk ke `http://localhost:1880`.
3. Klik menu di bagian kanan atas.
4. Pilih **Import**.
5. Masukkan file `flow_node_red.json`.
6. Klik **Import**.
7. Setelah flow muncul, klik **Deploy**.
8. Buka Dashboard melalui `http://localhost:1880/ui`.

## 5. Cara Menjalankan Python

1. Buka terminal pada folder proyek.
2. Pastikan library MQTT sudah terpasang dengan perintah:

   `python -m pip install paho-mqtt`

3. Jalankan program menggunakan perintah:

   `python simulasi_esp32.py`

4. Jika berhasil, terminal akan menampilkan pesan bahwa Python sudah terhubung ke broker MQTT.
5. Data suhu akan dikirim secara otomatis setiap 3 detik.

## 6. Pengujian

Pengujian dilakukan dengan mencoba setiap fitur yang tersedia pada Dashboard.

**a. Monitoring Suhu**

Melihat perubahan suhu pada Gauge yang diperbarui setiap 3 detik.

**b. Kontrol Relay**

Mengubah posisi Switch menjadi ON dan OFF. Setelah itu, melihat apakah perintah sudah diterima oleh Python melalui terminal.

**c. Pengaturan PWM**

Menggeser Slider untuk mengatur nilai PWM dari 0 sampai 255. Nilai yang diterima akan ditampilkan pada terminal Python.

**d. Dokumentasi**

Mengambil screenshot Dashboard dan merekam video demonstrasi maksimal 60 detik yang memperlihatkan fitur monitoring suhu, kontrol relay, dan pengaturan PWM.

## 7. Catatan

- NIM yang digunakan pada topik MQTT adalah `24100101199`.
- Broker MQTT menggunakan alamat `127.0.0.1` dengan port `1883`.
- Mosquitto, Node-RED, dan Python dijalankan pada komputer yang sama.
- Proyek ini masih berupa simulasi menggunakan Python, bukan menggunakan ESP32 secara langsung.
- Relay dan LED hanya disimulasikan melalui program Python, sehingga tidak mengendalikan perangkat fisik.

**Demikian panduan singkat untuk menjalankan dan menguji proyek Dashboard Node-RED ini.**
