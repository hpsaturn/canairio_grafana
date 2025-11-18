#!/usr/bin/env python3
"""
Test script for CanAirIO dynamic dashboard system
"""

from influxdb import InfluxDBClient
import json

# Test connection and data retrieval
def test_system():
    print("🔍 Testing CanAirIO Dynamic Dashboard System")
    print("=" * 50)
    
    try:
        # Connect to InfluxDB
        client = InfluxDBClient(host='localhost', port=8086, database='canairio')
        
        # Get stations
        query = 'SHOW TAG VALUES FROM fixed_stations_01 WITH KEY = "name" LIMIT 5'
        result = client.query(query)
        
        stations = []
        for point in result.get_points():
            stations.append(point['value'])
        
        print(f"✅ Found {len(stations)} stations:")
        for station in stations:
            print(f"   - {station}")
        
        # Test data retrieval for one station
        if stations:
            # test_station = "D2GTTGOTD70C9A"
            test_station = stations[0]
            print(f"\n📊 Testing data retrieval for station: {test_station}")
            
            data_query = f'SELECT mean("pm25") as pm25, mean("pm10") as pm10, mean("tmp") as temp, mean("hum") as humidity FROM fixed_stations_01 WHERE \"name\" = \'{test_station}\' AND time > now() - 1h GROUP BY time(3h)'
            
            try:
                data_result = client.query(data_query)
                points = list(data_result.get_points())
                
                if points:
                    print(f"✅ Data available for {test_station}:")
                    for point in points[:3]:  # Show first 3 data points
                        print(f"   Time: {point.get('time', 'N/A')}")
                        print(f"   PM2.5: {point.get('pm25', 'N/A')} µg/m³")
                        print(f"   PM10: {point.get('pm10', 'N/A')} µg/m³")
                        print(f"   Temp: {point.get('temp', 'N/A')}°C")
                        print(f"   Humidity: {point.get('humidity', 'N/A')}%")
                        print("   ---")
                else:
                    print(f"⚠️  No recent data found for {test_station}")
                    
            except Exception as e:
                print(f"❌ Data query failed: {e}")
        
        print("\n✅ System test completed successfully!")
        print("\n🚀 Ready to run: python3 dynamic_dashboard_system_canairio.py")
        
    except Exception as e:
        print(f"❌ System test failed: {e}")

if __name__ == "__main__":
    test_system()
