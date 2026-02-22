import os
from flask import Flask, render_template
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'rahasia_default_123')

# --- DATA UNTUK KARTU METRIK ---
ocean_metrics = {
    'suhu': {'label': 'Suhu Permukaan', 'nilai': '28.5', 'satuan': '°C', 'status': 'Normal', 'icon': 'fa-temperature-half', 'text_color': 'text-orange-500', 'bg_color': 'bg-orange-50/80', 'border_color': 'border-orange-100'},
    'arus': {'label': 'Kecepatan Arus', 'nilai': '1.24', 'satuan': 'm/s', 'status': 'Stabil', 'icon': 'fa-water', 'text_color': 'text-cyan-500', 'bg_color': 'bg-cyan-50/80', 'border_color': 'border-cyan-100'},
    'pencemaran': {'label': 'Indeks Pencemaran', 'nilai': '15', 'satuan': 'AQI', 'status': 'Sangat Baik', 'icon': 'fa-leaf', 'text_color': 'text-emerald-500', 'bg_color': 'bg-emerald-50/80', 'border_color': 'border-emerald-100'},
    'risiko': {'label': 'Risiko Ekosistem', 'nilai': 'Rendah', 'satuan': '', 'status': 'Aman Terkendali', 'icon': 'fa-shield-heart', 'text_color': 'text-blue-500', 'bg_color': 'bg-blue-50/80', 'border_color': 'border-blue-100'}
}

# --- DATA DINAMIS UNTUK GRAFIK (CHART) ---
chart_data = {
    'labels': ['Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Sabtu', 'Minggu'],
    'suhu': [28.2, 28.5, 28.4, 28.7, 28.6, 28.5, 28.3],
    'arus': [1.1, 1.2, 1.15, 1.3, 1.25, 1.24, 1.18]
}

# --- DATA DINAMIS UNTUK PETA GEOSPASIAL ---
# Koordinat difokuskan di perairan Indonesia (misal: Laut Jawa)
map_markers = [
    {'id': 'Sektor Utara (A)', 'lat': -5.3, 'lng': 110.2, 'status': 'Aman', 'suhu': 28.5, 'color': 'green'},
    {'id': 'Sektor Timur (B)', 'lat': -5.8, 'lng': 112.5, 'status': 'Waspada', 'suhu': 29.1, 'color': 'orange'},
    {'id': 'Sektor Selatan (C)', 'lat': -6.5, 'lng': 109.8, 'status': 'Aman', 'suhu': 27.8, 'color': 'green'},
    {'id': 'Sektor Barat (D)', 'lat': -5.9, 'lng': 107.5, 'status': 'Bahaya', 'suhu': 30.5, 'color': 'red'},
]

# --- DATA RIWAYAT TABEL ---
history_data = [
    {'id': 1, 'waktu': '2026-02-22 10:00', 'lokasi': 'Sektor Utara (A)', 'suhu': 28.5, 'arus': 1.24, 'pencemaran': 15, 'status': 'Aman'},
    {'id': 2, 'waktu': '2026-02-22 09:00', 'lokasi': 'Sektor Timur (B)', 'suhu': 29.1, 'arus': 2.10, 'pencemaran': 45, 'status': 'Waspada'},
    {'id': 3, 'waktu': '2026-02-22 08:00', 'lokasi': 'Sektor Barat (D)', 'suhu': 30.5, 'arus': 0.50, 'pencemaran': 80, 'status': 'Bahaya'},
]

# --- ROUTING ---
@app.route('/')
def dashboard():
    return render_template('dashboard.html', metrics=ocean_metrics, chart=chart_data, active_page='dashboard')

@app.route('/data')
def data_log():
    return render_template('data.html', data=history_data, active_page='data')

@app.route('/peta')
def peta_geospasial():
    return render_template('map.html', markers=map_markers, active_page='peta')

from datetime import datetime
import random
from flask import jsonify

# API Khusus untuk Grafik Dashboard Real-time
@app.route('/api/chart-realtime')
def chart_realtime():
    waktu_sekarang = datetime.now().strftime("%H:%M:%S")
    return jsonify({
        'waktu': waktu_sekarang,
        'suhu': round(random.uniform(28.0, 30.0), 2),
        'arus': round(random.uniform(1.0, 2.5), 2)
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)