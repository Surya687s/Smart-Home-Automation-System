# 🏠 Smart Home Automation Dashboard

A python smart home simulation built with **Flask**, **SQLite**, and a simulated **MQTT** broker — featuring a sleek, real-time dark-themed dashboard for managing devices, rooms, schedules, and event logs.

![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-2.x-000000?style=flat-square&logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-3-003B57?style=flat-square&logo=sqlite&logoColor=white)
![MQTT](https://img.shields.io/badge/MQTT-Simulated-660066?style=flat-square&logo=mqtt&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

---

## ✨ Features

- **⚡ Live Dashboard** — at-a-glance stats for total devices, online status, active devices, scheduled tasks, average temperature, and 24-hour event count
- **💡 Device Management** — add, control, and remove smart devices (lights, fans, AC units, locks, doors, cameras, TVs, thermostats, sensors, speakers, appliances) with searchable, filterable grid views
- **🏠 Room View** — devices grouped and toggleable by room with live active/total counts
- **⏰ Automation Schedules** — create time-based, day-of-week recurring schedules to automatically turn devices on/off
- **📋 Event Log** — full audit trail of manual and scheduled device actions
- **📡 MQTT Message Log** — simulated real-time broker traffic for every device action and sensor reading
- **🌡️ Sensor Simulation** — background thread generates realistic temperature & humidity readings every 30 seconds
- **🎨 Polished UI** — responsive, glassmorphic dark interface with smooth animations, toasts, and modals — no frontend framework required

---

## 🖥️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, Flask |
| Database | SQLite |
| Messaging | Simulated MQTT broker (in-process) |
| Frontend | Vanilla JS, HTML5, CSS3 |
| Fonts | Space Grotesk, JetBrains Mono |

---

## 📂 Project Structure

```
smart-home-dashboard/
├── app.py              # Flask app, API routes, MQTT simulator, scheduler & sensor threads
├── smarthome.db         # SQLite database (auto-created on first run)
└── README.md
```

> The dashboard HTML/CSS/JS is served directly from a Python string (`DASHBOARD_HTML`) inside `app.py` — no separate template files needed.

---

## 🚀 Getting Started

### Prerequisites

- Python 3.9+
- `pip`

### Installation

```bash
git clone https://github.com/<your-username>/smart-home-dashboard.git
cd smart-home-dashboard
pip install flask
```

### Run

```bash
python app.py
```

The app will:
1. Initialize the SQLite database with **12 demo devices** and **5 demo schedules**
2. Start background threads for sensor simulation and schedule execution
3. Launch the Flask server

Open your browser to:

```
http://localhost:5000
```

---

## 🔌 API Reference

### Devices

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/devices` | List all devices |
| `GET` | `/api/devices/<id>` | Get a single device |
| `POST` | `/api/devices` | Add a new device |
| `POST` | `/api/devices/<id>/control` | Update device state/value |
| `DELETE` | `/api/devices/<id>` | Remove a device |

### Schedules

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/schedules` | List all schedules |
| `POST` | `/api/schedules` | Create a schedule |
| `PUT` | `/api/schedules/<id>` | Update a schedule |
| `DELETE` | `/api/schedules/<id>` | Delete a schedule |

### Monitoring

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/events?limit=50` | Recent device events |
| `GET` | `/api/sensors/<device_id>?hours=6` | Historical sensor readings |
| `GET` | `/api/stats` | Aggregate dashboard statistics |
| `GET` | `/api/mqtt/messages` | Recent simulated MQTT traffic |
| `GET` | `/api/rooms` | List of distinct rooms |

**Example — toggle a device on:**

```bash
curl -X POST http://localhost:5000/api/devices/1/control \
  -H "Content-Type: application/json" \
  -d '{"state": "on"}'
```

**Example — create a schedule:**

```bash
curl -X POST http://localhost:5000/api/schedules \
  -H "Content-Type: application/json" \
  -d '{"device_id": 1, "action": "off", "schedule_time": "22:00", "days": "1111111", "label": "Lights out"}'
```

---

## 🗄️ Database Schema

| Table | Purpose |
|---|---|
| `devices` | Device metadata, current state/value, room, icon, color |
| `schedules` | Recurring automation rules tied to a device |
| `events` | Audit log of manual and scheduled actions |
| `sensor_readings` | Time-series temperature/humidity data |

---

## ⚙️ How It Works

- **MQTT Simulation** — `MQTTSimulator` mimics a pub/sub broker in-process, logging every published message (device commands, sensor readings, new device registrations) without requiring real hardware or an external broker.
- **Scheduler Thread** — runs every 60 seconds, checks for schedules matching the current time and day, and fires the corresponding device action.
- **Sensor Thread** — runs every 30 seconds, generating realistic temperature/humidity values for thermostat, sensor, and AC-type devices, with automatic pruning of readings older than 24 hours.
- **Frontend Auto-Refresh** — the dashboard polls `/api/devices` and `/api/stats` every 15 seconds to stay in sync with backend/automation changes.

---

## 🛣️ Roadmap

- [ ] Real MQTT broker integration (e.g. Mosquitto)
- [ ] User authentication & multi-home support
- [ ] WebSocket-based live updates (replace polling)
- [ ] Historical energy usage charts
- [ ] Voice assistant integration

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

## 👤 Author

**Surya Datta**
