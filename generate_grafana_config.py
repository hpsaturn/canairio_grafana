#!/usr/bin/env python3
"""
Generate Grafana dashboard configuration for CanAirIO stations
"""

import json

# Configuration
MEASUREMENT = "fixed_stations_01"

def generate_config(station_name):
    """Generate Grafana dashboard configuration for a specific station"""
    
    # Air quality dashboard template
    dashboard_template = {
        "dashboard": {
            "title": f"Air Quality Station: {station_name}",
            "tags": ["air-quality", "canairio", "station"],
            "timezone": "browser",
            "panels": [
                # PM2.5 Panel
                {
                    "title": "PM2.5 Concentration",
                    "type": "timeseries",
                    "targets": [
                        {
                            "query": f'SELECT mean("pm25") FROM "{MEASUREMENT}" WHERE \"name\" = \'{station_name}\' AND $timeFilter GROUP BY time($__interval) fill(null)',
                            "rawQuery": True
                        }
                    ],
                    "gridPos": {"h": 8, "w": 12, "x": 0, "y": 0},
                    "fieldConfig": {
                        "defaults": {
                            "color": {"mode": "palette-classic"},
                            "unit": "µg/m³",
                            "min": 0
                        }
                    }
                },
                # PM10 Panel
                {
                    "title": "PM10 Concentration",
                    "type": "timeseries",
                    "targets": [
                        {
                            "query": f'SELECT mean("pm10") FROM "{MEASUREMENT}" WHERE \"name\" = \'{station_name}\' AND $timeFilter GROUP BY time($__interval) fill(null)',
                            "rawQuery": True
                        }
                    ],
                    "gridPos": {"h": 8, "w": 12, "x": 12, "y": 0},
                    "fieldConfig": {
                        "defaults": {
                            "color": {"mode": "palette-classic"},
                            "unit": "µg/m³",
                            "min": 0
                        }
                    }
                },
                # Temperature Panel
                {
                    "title": "Temperature",
                    "type": "timeseries",
                    "targets": [
                        {
                            "query": f'SELECT mean("tmp") FROM "{MEASUREMENT}" WHERE \"name\" = \'{station_name}\' AND $timeFilter GROUP BY time($__interval) fill(null)',
                            "rawQuery": True
                        }
                    ],
                    "gridPos": {"h": 8, "w": 12, "x": 0, "y": 8},
                    "fieldConfig": {
                        "defaults": {
                            "color": {"mode": "palette-classic"},
                            "unit": "celsius",
                            "min": -10
                        }
                    }
                },
                # Humidity Panel
                {
                    "title": "Humidity",
                    "type": "timeseries",
                    "targets": [
                        {
                            "query": f'SELECT mean("hum") FROM "{MEASUREMENT}" WHERE \"name\" = \'{station_name}\' AND $timeFilter GROUP BY time($__interval) fill(null)',
                            "rawQuery": True
                        }
                    ],
                    "gridPos": {"h": 8, "w": 12, "x": 12, "y": 8},
                    "fieldConfig": {
                        "defaults": {
                            "color": {"mode": "palette-classic"},
                            "unit": "percent",
                            "min": 0,
                            "max": 100
                        }
                    }
                },
                # CO2 Panel
                {
                    "title": "CO2 Concentration",
                    "type": "timeseries",
                    "targets": [
                        {
                            "query": f'SELECT mean("co2") FROM "{MEASUREMENT}" WHERE \"name\" = \'{station_name}\' AND $timeFilter GROUP BY time($__interval) fill(null)',
                            "rawQuery": True
                        }
                    ],
                    "gridPos": {"h": 8, "w": 12, "x": 0, "y": 16},
                    "fieldConfig": {
                        "defaults": {
                            "color": {"mode": "palette-classic"},
                            "unit": "ppm",
                            "min": 0
                        }
                    }
                },
                # Battery Level Panel
                {
                    "title": "Battery Level",
                    "type": "timeseries",
                    "targets": [
                        {
                            "query": f'SELECT mean("bat") FROM "{MEASUREMENT}" WHERE \"name\" = \'{station_name}\' AND $timeFilter GROUP BY time($__interval) fill(null)',
                            "rawQuery": True
                        }
                    ],
                    "gridPos": {"h": 8, "w": 12, "x": 12, "y": 16},
                    "fieldConfig": {
                        "defaults": {
                            "color": {"mode": "palette-classic"},
                            "unit": "percent",
                            "min": 0,
                            "max": 100
                        }
                    }
                }
            ],
            "time": {
                "from": "now-6h",
                "to": "now"
            }
        },
        "folderId": 0,
        "overwrite": False
    }
    
    return dashboard_template

def main():
    print("🚀 Grafana Dashboard Configuration Generator for CanAirIO")
    print("=" * 60)
    
    # Example: Generate config for a specific station
    station_name = "D29ESP32DE725BE"
    
    print(f"📊 Generating configuration for station: {station_name}")
    
    config = generate_config(station_name)
    
    # Save to file
    filename = f"grafana_dashboard_{station_name}.json"
    with open(filename, 'w') as f:
        json.dump(config, f, indent=2)
    
    print(f"✅ Configuration saved to: {filename}")
    print(f"📋 Dashboard panels created:")
    
    for panel in config["dashboard"]["panels"]:
        print(f"   • {panel['title']}")
    
    print(f"\n🎯 To create this dashboard in Grafana:")
    print(f"   curl -X POST http://localhost:3000/api/dashboards/db \\")
    print(f"        -H 'Content-Type: application/json' \\")
    print(f"        -u admin:admin \\")
    print(f"        -d @{filename}")

if __name__ == "__main__":
    main()
