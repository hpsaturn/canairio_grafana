# 🏭 CanAirIO Dynamic Dashboard System

## 📋 Overview
This system automatically creates Grafana dashboards for each air quality station in the CanAirIO database. It monitors the `fixed_stations_01` measurement and generates individual dashboards for each station.

## 🎯 Target
- Database: `canairio`
- Measurement: `fixed_stations_01`
- Key Field: `name` (station identifier)

## 📊 Available Air Quality Fields
- `pm25` - Particulate Matter 2.5 (µg/m³)
- `pm10` - Particulate Matter 10 (µg/m³)
- `tmp` - Temperature (°C)
- `hum` - Humidity (%)
- `co2` - CO2 Concentration (ppm)
- `bat` - Battery Level (%)
- `pm1` - Particulate Matter 1 (µg/m³)
- `rssi` - Signal Strength
- `geo` - Geographic location

## 🚀 Files Created

### 1. `dynamic_dashboard_system_canairio.py`
Main monitoring service that:
- Connects to InfluxDB and Grafana
- Discovers new stations automatically
- Creates individual dashboards for each station
- Monitors continuously for new stations

### 2. `generate_grafana_config.py`
Configuration generator that:
- Creates Grafana dashboard JSON configurations
- Supports all air quality parameters
- Generates ready-to-use dashboard files

### 3. `test_canairio_system.py`
System verification script that:
- Tests InfluxDB and Grafana connections
- Lists available stations
- Verifies data accessibility

## 🛠️ Usage

### Start the Dynamic System
```bash
python3 dynamic_dashboard_system_canairio.py
```

### Generate Individual Dashboard Config
```bash
python3 generate_grafana_config.py
```

### Test System Connections
```bash
python3 test_canairio_system.py
```

## 📈 Dashboard Features

Each station dashboard includes:
- **PM2.5 Concentration** - Time series with µg/m³ units
- **PM10 Concentration** - Time series with µg/m³ units  
- **Temperature** - Time series with Celsius units
- **Humidity** - Time series with percentage units
- **CO2 Concentration** - Time series with ppm units
- **Battery Level** - Time series with percentage units

## 🔧 Configuration

### InfluxDB Connection
- Host: `localhost`
- Port: `8086`
- Database: `canairio`

### Grafana Connection
- Host: `localhost`
- Port: `3000`
- Username: `admin`
- Password: `admin`

## 📊 Sample Stations Found
- 2DGESP32S24B21A
- 2DGTTGOT7D7F66
- 448314
- 66JESP32DE08656
- 66JESP32DE0AB2A
- ... and many more

## 🎯 Next Steps
1. Run `python3 dynamic_dashboard_system_canairio.py` to start automatic dashboard creation
2. Access Grafana at `http://localhost:3000`
3. Monitor new stations as they appear in the database

## ✅ Status
- ✅ InfluxDB connection verified
- ✅ Grafana connection verified
- ✅ Station discovery working
- ✅ Dashboard template ready
- ✅ System ready for deployment
