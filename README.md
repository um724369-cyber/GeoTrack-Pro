
# 🌍 GeoTrack Pro

### Intelligent Location Tracking & Geospatial Analytics System

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Streamlit](https://img.shields.io/badge/Framework-Streamlit-red)
![Database](https://img.shields.io/badge/Database-SQLite-green)
![Maps](https://img.shields.io/badge/Maps-Folium-orange)
![Status](https://img.shields.io/badge/Status-Functional-brightgreen)

## 📌 Project Overview

GeoTrack Pro is a Python-based location tracking and
geospatial analytics application developed as part of
the Pynexia Tech training program.

The application combines location detection, interactive
mapping, road routing, geofencing, vehicle movement
simulation, database management and geographical analytics
into a unified dashboard.

## 🎯 Project Objectives

- Detect approximate geographical locations using IP addresses.
- Support manual geographical coordinate entry.
- Visualize locations and routes on interactive maps.
- Maintain persistent location history.
- Identify geofence entry and exit events.
- Calculate road distances and estimated travel durations.
- Demonstrate vehicle movement through simulation.
- Generate analytical reports.

## 🚀 Key Features

| Module | Description |
|---|---|
| Dashboard | Location statistics and recent activity |
| Location Tracker | IP detection and manual coordinate entry |
| Location History | Searchable location records |
| Route Tracking | Chronological location visualization |
| Road Route Tracking | OSRM road-network routing |
| Vehicle Simulation | Animated vehicle movement |
| Geofencing | Virtual boundaries and entry/exit alerts |
| Analytics | Interactive geographical charts |
| CSV Export | Downloadable location and analytical reports |

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Core programming language |
| Streamlit | Web application interface |
| Folium | Interactive geographical maps |
| Streamlit-Folium | Map integration |
| SQLite | Local database |
| Pandas | Data processing |
| Plotly | Interactive analytics |
| Geopy | Geographical distance calculation |
| Requests | External API communication |
| IPWho.is | IP geolocation |
| OSRM | Road route calculation |
| OpenStreetMap | Map data |
| Git & GitHub | Version control |

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Interface]
    B --> C[Location Tracker]
    B --> D[Road Routing]
    B --> E[Geofencing]
    B --> F[Vehicle Simulation]
    B --> G[Analytics]
    C --> H[IP Geolocation API]
    C --> I[SQLite Database]
    D --> J[OSRM API]
    E --> I
    G --> I
    C --> K[Folium Maps]
    D --> K
    E --> K
    F --> K
    K --> L[Interactive Visualization]
```

## 📁 Project Structure

```text
GeoTrack-Pro/
├── .streamlit/
│   └── config.toml
├── .gitignore
├── app.py
├── database.py
├── analytics.py
├── geofence.py
├── road_routing.py
├── simulation.py
├── styles.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.11
- Git
- Internet connection
- Modern web browser

### 1. Clone the Repository

```bash
git clone https://github.com/um724369-cyber/GeoTrack-Pro.git
cd GeoTrack-Pro
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

Windows:

```powershell
.\venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Initialize the Database

```bash
python database.py
```

### 6. Run the Application

```bash
streamlit run app.py
```

Open the application at:

http://localhost:8501

## 📊 Application Workflow

1. Detect an IP-based location or enter coordinates manually.
2. Preview the geographical location.
3. Save location details to the database.
4. View and search location history.
5. Visualize recorded locations and routes.
6. Calculate road routes and estimated travel durations.
7. Configure geofence boundaries.
8. Analyze location records and export reports.

## 💼 Real-World Applications

- Transport and logistics management
- Fleet monitoring demonstrations
- Delivery route planning
- Geographical data analysis
- Geofence-based monitoring
- Educational location tracking systems

## 🔒 Privacy and Limitations

- IP-based geolocation provides approximate locations.
- Vehicle movement is simulated, not live GPS tracking.
- Geofence events are calculated from saved location records.
- Road distances and durations are estimates.
- External APIs may have usage limits or temporary outages.
- Private location databases are excluded from version control.
- Location tracking should only be performed with appropriate consent.

## 🔮 Future Enhancements

- Permission-based live GPS tracking
- Mobile application integration
- Multi-vehicle fleet management
- User authentication
- Cloud database integration
- Real-time notifications
- Advanced route optimization

## 👨‍💻 Developer

**Umer Mansuri**

Python Development Training Project

**Training Organization:** Pynexia Tech

**GitHub:** https://github.com/um724369-cyber

---

### GeoTrack Pro

*Track. Visualize. Analyze.*

---

## 📸 Application Screenshots

### 1. Dashboard
System overview, location statistics and interactive map.

![Dashboard](screenshots/dashboard.jpg)

### 2. Location Tracker
IP-based location detection and manual coordinate entry.

![Location Tracker](screenshots/location-tracker.jpg)

![Location Details](screenshots/location-tracker2.jpg)

### 3. Location History
Stored location records and CSV export.

![Location History](screenshots/location-history.jpg)

### 4. Route Tracking
Geographical route visualization between recorded locations.

![Route Tracking](screenshots/route-tracking.jpg)

### 5. Road Route Tracking
Road-network routing using OSRM and OpenStreetMap.

![Road Routing](screenshots/road-routing.jpg)

### 6. Vehicle Tracking Simulation
Animated vehicle movement with estimated speed, distance and duration.

![Vehicle Simulation](screenshots/vehicle-simulation.jpg)

![Trip Information](screenshots/vehicle-simulation1.jpg)

### 7. Geofencing
Virtual geographical boundaries and location status monitoring.

![Geofencing](screenshots/geofencing.jpg)

### 8. Geofence Entry and Exit Events
Boundary crossing detection, alerts and event history.

![Geofence Events](screenshots/geofence-events.jpg)

### 9. Location Analytics
Interactive charts, tracking statistics and analytical reports.

![Analytics](screenshots/analytics.jpg)

![Detailed Analytics](screenshots/analytics1.jpg)

### 10. About GeoTrack Pro
Project information and system overview.

![About](screenshots/about.jpg)

---

<p align="center">
  <b>🌍 GeoTrack Pro</b><br>
  Track. Visualize. Analyze.
</p>
