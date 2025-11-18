#!/usr/bin/env python3
"""
Dynamic Grafana Dashboard Generation System for CanAirIO Air Quality Stations
Automatically creates dashboards for each air quality station in fixed_stations_01
"""

import json
import time
import requests
from influxdb import InfluxDBClient
from datetime import datetime
import threading
import logging

# Configuration for CanAirIO database
CONFIG = {
    'influxdb': {
        'host': 'localhost',
        'port': 8086,
        'database': 'canairio',
        'username': '',
        'password': ''
    },
    'grafana': {
        'host': 'localhost',
        'port': 3000,
        'username': 'admin',
        'password': 'admin'
    },
    'monitoring': {
        'check_interval': 60,  # seconds
        'measurement': 'fixed_stations_01'
    }
}

# Air quality dashboard template
AIR_QUALITY_DASHBOARD_TEMPLATE = {
    'dashboard': {
        'title': 'Air Quality Station: {station_name}',
        'tags': ['air-quality', 'canairio', 'station'],
        'timezone': 'browser',
        'panels': [
            # PM2.5 Panel
            {
                'title': 'PM2.5 Concentration',
                'type': 'timeseries',
                'targets': [
                    {
                        'query': f'SELECT mean("pm25") FROM "{CONFIG["monitoring"]["measurement"]}" WHERE \"name\" = \'{station_name}\' AND $timeFilter GROUP BY time($__interval) fill(null)',
                        'rawQuery': True
                    }
                ],
                'gridPos': {'h': 8, 'w': 12, 'x': 0, 'y': 0},
                'fieldConfig': {
                    'defaults': {
                        'color': {'mode': 'palette-classic'},
                        'unit': 'µg/m³',
                        'min': 0
                    }
                }
            },
            # PM10 Panel
            {
                'title': 'PM10 Concentration',
                'type': 'timeseries',
                'targets': [
                    {
                        'query': f'SELECT mean("pm10") FROM "{CONFIG["monitoring"]["measurement"]}" WHERE \"name\" = \'{station_name}\' AND $timeFilter GROUP BY time($__interval) fill(null)',
                        'rawQuery': True
                    }
                ],
                'gridPos': {'h': 8, 'w': 12, 'x': 12, 'y': 0},
                'fieldConfig': {
                    'defaults': {
                        'color': {'mode': 'palette-classic'},
                        'unit': 'µg/m³',
                        'min': 0
                    }
                }
            },
            # Temperature Panel
            {
                'title': 'Temperature',
                'type': 'timeseries',
                'targets': [
                    {
                        'query': f'SELECT mean("tmp") FROM "{CONFIG["monitoring"]["measurement"]}" WHERE \"name\" = \'{station_name}\' AND $timeFilter GROUP BY time($__interval) fill(null)',
                        'rawQuery': True
                    }
                ],
                'gridPos': {'h': 8, 'w': 12, 'x': 0, 'y': 8},
                'fieldConfig': {
                    'defaults': {
                        'color': {'mode': 'palette-classic'},
                        'unit': 'celsius',
                        'min': -10
                    }
                }
            },
            # Humidity Panel
            {
                'title': 'Humidity',
                'type': 'timeseries',
                'targets': [
                    {
                        'query': f'SELECT mean("hum") FROM "{CONFIG["monitoring"]["measurement"]}" WHERE \"name\" = \'{station_name}\' AND $timeFilter GROUP BY time($__interval) fill(null)',
                        'rawQuery': True
                    }
                ],
                'gridPos': {'h': 8, 'w': 12, 'x': 12, 'y': 8},
                'fieldConfig': {
                    'defaults': {
                        'color': {'mode': 'palette-classic'},
                        'unit': 'percent',
                        'min': 0,
                        'max': 100
                    }
                }
            },
            # CO2 Panel
            {
                'title': 'CO2 Concentration',
                'type': 'timeseries',
                'targets': [
                    {
                        'query': f'SELECT mean("co2") FROM "{CONFIG["monitoring"]["measurement"]}" WHERE \"name\" = \'{station_name}\' AND $timeFilter GROUP BY time($__interval) fill(null)',
                        'rawQuery': True
                    }
                ],
                'gridPos': {'h': 8, 'w': 12, 'x': 0, 'y': 16},
                'fieldConfig': {
                    'defaults': {
                        'color': {'mode': 'palette-classic'},
                        'unit': 'ppm',
                        'min': 0
                    }
                }
            },
            # Battery Level Panel
            {
                'title': 'Battery Level',
                'type': 'timeseries',
                'targets': [
                    {
                        'query': f'SELECT mean("bat") FROM "{CONFIG["monitoring"]["measurement"]}" WHERE \"name\" = \'{station_name}\' AND $timeFilter GROUP BY time($__interval) fill(null)',
                        'rawQuery': True
                    }
                ],
                'gridPos': {'h': 8, 'w': 12, 'x': 12, 'y': 16},
                'fieldConfig': {
                    'defaults': {
                        'color': {'mode': 'palette-classic'},
                        'unit': 'percent',
                        'min': 0,
                        'max': 100
                    }
                }
            }
        ],
        'time': {
            'from': 'now-6h',
            'to': 'now'
        }
    },
    'folderId': 0,
    'overwrite': False
}

class DynamicDashboardSystem:
    def __init__(self, config):
        self.config = config
        self.influx_client = None
        self.grafana_url = f"http://{config['grafana']['host']}:{config['grafana']['port']}"
        self.grafana_auth = (config['grafana']['username'], config['grafana']['password'])
        self.created_dashboards = set()
        
        # Setup logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s'
        )
        self.logger = logging.getLogger(__name__)
        
    def connect_influxdb(self):
        """Connect to InfluxDB"""
        try:
            self.influx_client = InfluxDBClient(
                host=self.config['influxdb']['host'],
                port=self.config['influxdb']['port'],
                database=self.config['influxdb']['database'],
                username=self.config['influxdb']['username'],
                password=self.config['influxdb']['password']
            )
            self.logger.info(f"Connected to InfluxDB: {self.config['influxdb']['host']}:{self.config['influxdb']['port']}")
            return True
        except Exception as e:
            self.logger.error(f"Failed to connect to InfluxDB: {e}")
            return False
    
    def get_stations(self):
        """Get all unique station names from the measurement"""
        try:
            query = f'SHOW TAG VALUES FROM {self.config["monitoring"]["measurement"]} WITH KEY = "name"'
            result = self.influx_client.query(query)
            
            stations = []
            for point in result.get_points():
                stations.append(point['value'])
            
            self.logger.info(f"Found {len(stations)} stations")
            return stations
        except Exception as e:
            self.logger.error(f"Error getting stations: {e}")
            return []
    
    def create_grafana_dashboard(self, station_name):
        """Create a Grafana dashboard for a specific station"""
        try:
            # Create dashboard configuration
            dashboard_config = json.loads(json.dumps(AIR_QUALITY_DASHBOARD_TEMPLATE))
            dashboard_config['dashboard']['title'] = dashboard_config['dashboard']['title'].format(station_name=station_name)
            
            # Update all panel queries with the station name
            for panel in dashboard_config['dashboard']['panels']:
                for target in panel['targets']:
                    target['query'] = target['query'].format(station_name=station_name)
            
            # Send request to Grafana
            url = f"{self.grafana_url}/api/dashboards/db"
            response = requests.post(url, json=dashboard_config, auth=self.grafana_auth)
            
            if response.status_code == 200:
                self.logger.info(f"Created dashboard for station: {station_name}")
                return True
            else:
                self.logger.error(f"Failed to create dashboard for {station_name}: {response.status_code} - {response.text}")
                return False
                
        except Exception as e:
            self.logger.error(f"Error creating dashboard for {station_name}: {e}")
            return False
    
    def check_and_create_dashboards(self):
        """Check for new stations and create dashboards"""
        try:
            stations = self.get_stations()
            
            for station in stations:
                if station not in self.created_dashboards:
                    self.logger.info(f"Creating dashboard for new station: {station}")
                    if self.create_grafana_dashboard(station):
                        self.created_dashboards.add(station)
            
            self.logger.info(f"Total dashboards created: {len(self.created_dashboards)}")
            
        except Exception as e:
            self.logger.error(f"Error in dashboard creation cycle: {e}")
    
    def run(self):
        """Main monitoring loop"""
        if not self.connect_influxdb():
            return
        
        self.logger.info("Starting dynamic dashboard system for CanAirIO stations")
        
        try:
            while True:
                self.check_and_create_dashboards()
                time.sleep(self.config['monitoring']['check_interval'])
                
        except KeyboardInterrupt:
            self.logger.info("Stopping dynamic dashboard system")
        except Exception as e:
            self.logger.error(f"Unexpected error: {e}")

def main():
    system = DynamicDashboardSystem(CONFIG)
    system.run()

if __name__ == "__main__":
    main()
