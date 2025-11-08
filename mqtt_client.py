"""
MQTT Client for Home Security IoT System
This module handles MQTT connections and sensor data collection
"""

import paho.mqtt.client as mqtt
import json
import time
from datetime import datetime

class SecurityMQTTClient:
    def __init__(self, broker="broker.hivemq.com", port=1883):
        self.broker = broker
        self.port = port
        self.client = mqtt.Client()
        self.sensor_data = {
            'motion': 0,
            'door': 'Closed',
            'temperature': 22.0,
            'smoke': 0,
            'humidity': 50.0,
            'last_update': None
        }
        
        # Set up callbacks
        self.client.on_connect = self.on_connect
        self.client.on_message = self.on_message
        self.client.on_disconnect = self.on_disconnect
        
    def on_connect(self, client, userdata, flags, rc):
        """Callback when connected to MQTT broker"""
        if rc == 0:
            print(f"Connected to MQTT broker at {self.broker}:{self.port}")
            # Subscribe to all sensor topics
            client.subscribe("home/sensors/#")
            print("Subscribed to home/sensors/#")
        else:
            print(f"Failed to connect, return code {rc}")
    
    def on_disconnect(self, client, userdata, rc):
        """Callback when disconnected from MQTT broker"""
        if rc != 0:
            print("Unexpected disconnection. Attempting to reconnect...")
            
    def on_message(self, client, userdata, msg):
        """Callback when message is received"""
        try:
            topic = msg.topic
            payload = msg.payload.decode('utf-8')
            
            print(f"Received message on {topic}: {payload}")
            
            # Parse topic and update sensor data
            if 'motion' in topic:
                self.sensor_data['motion'] = int(payload)
            elif 'door' in topic:
                self.sensor_data['door'] = 'Open' if int(payload) == 1 else 'Closed'
            elif 'temperature' in topic:
                self.sensor_data['temperature'] = float(payload)
            elif 'smoke' in topic:
                self.sensor_data['smoke'] = int(payload)
            elif 'humidity' in topic:
                self.sensor_data['humidity'] = float(payload)
            
            self.sensor_data['last_update'] = datetime.now().isoformat()
            
        except Exception as e:
            print(f"Error processing message: {e}")
    
    def connect(self):
        """Connect to MQTT broker"""
        try:
            self.client.connect(self.broker, self.port, 60)
            self.client.loop_start()
            return True
        except Exception as e:
            print(f"Failed to connect to MQTT broker: {e}")
            return False
    
    def disconnect(self):
        """Disconnect from MQTT broker"""
        self.client.loop_stop()
        self.client.disconnect()
    
    def get_sensor_data(self):
        """Get current sensor data"""
        return self.sensor_data.copy()
    
    def publish_test_data(self):
        """Publish test data to topics (for testing)"""
        import random
        
        self.client.publish("home/sensors/motion", str(random.choice([0, 1])))
        self.client.publish("home/sensors/door", str(random.choice([0, 1])))
        self.client.publish("home/sensors/temperature", str(round(random.uniform(18, 28), 1)))
        self.client.publish("home/sensors/smoke", str(random.choice([0, 0, 0, 1])))
        self.client.publish("home/sensors/humidity", str(round(random.uniform(40, 60), 1)))

# Example usage
if __name__ == "__main__":
    # Create MQTT client
    mqtt_client = SecurityMQTTClient()
    
    # Connect to broker
    if mqtt_client.connect():
        print("MQTT client started successfully")
        
        # Keep running and print sensor data every 5 seconds
        try:
            while True:
                time.sleep(5)
                data = mqtt_client.get_sensor_data()
                print(f"\nCurrent sensor data: {json.dumps(data, indent=2)}")
                
                # Optionally publish test data
                # mqtt_client.publish_test_data()
                
        except KeyboardInterrupt:
            print("\nShutting down...")
            mqtt_client.disconnect()
    else:
        print("Failed to start MQTT client")
