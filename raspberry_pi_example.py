"""
Raspberry Pi Home Security Sensor Node
Reads GPIO sensors and publishes data via MQTT

Hardware connections:
- PIR Motion Sensor: GPIO 17
- Door Sensor: GPIO 27
- DHT22 Temp/Humidity: GPIO 4
- MQ-2 Smoke Sensor: GPIO 22

Install dependencies:
pip install paho-mqtt RPi.GPIO adafruit-circuitpython-dht
"""

import time
import json
import paho.mqtt.client as mqtt
import board
import adafruit_dht

try:
    import RPi.GPIO as GPIO
except ImportError:
    print("RPi.GPIO not available. Running in simulation mode.")
    GPIO = None

# MQTT Configuration
MQTT_BROKER = "broker.hivemq.com"
MQTT_PORT = 1883
MQTT_CLIENT_ID = "RaspberryPi_SecurityNode_1"

# MQTT Topics
TOPIC_MOTION = "home/sensors/motion"
TOPIC_DOOR = "home/sensors/door"
TOPIC_TEMPERATURE = "home/sensors/temperature"
TOPIC_HUMIDITY = "home/sensors/humidity"
TOPIC_SMOKE = "home/sensors/smoke"
TOPIC_STATUS = "home/sensors/status"

# GPIO Pin Configuration
PIR_PIN = 17
DOOR_PIN = 27
SMOKE_PIN = 22

# DHT Sensor
DHT_PIN = board.D4

class SecuritySensorNode:
    def __init__(self):
        self.mqtt_client = None
        self.dht_device = None
        self.last_motion = 0
        self.last_door = 0
        self.setup_gpio()
        self.setup_mqtt()
        
    def setup_gpio(self):
        """Initialize GPIO pins"""
        if GPIO is None:
            print("GPIO not available - running in simulation mode")
            return
            
        GPIO.setmode(GPIO.BCM)
        GPIO.setwarnings(False)
        
        # Setup input pins
        GPIO.setup(PIR_PIN, GPIO.IN)
        GPIO.setup(DOOR_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP)
        GPIO.setup(SMOKE_PIN, GPIO.IN)
        
        # Setup DHT sensor
        try:
            self.dht_device = adafruit_dht.DHT22(DHT_PIN)
            print("DHT22 sensor initialized")
        except Exception as e:
            print(f"Failed to initialize DHT22: {e}")
        
        print("GPIO pins configured")
    
    def setup_mqtt(self):
        """Initialize MQTT client"""
        self.mqtt_client = mqtt.Client(MQTT_CLIENT_ID)
        self.mqtt_client.on_connect = self.on_connect
        self.mqtt_client.on_disconnect = self.on_disconnect
        
        try:
            self.mqtt_client.connect(MQTT_BROKER, MQTT_PORT, 60)
            self.mqtt_client.loop_start()
            print(f"Connected to MQTT broker at {MQTT_BROKER}:{MQTT_PORT}")
        except Exception as e:
            print(f"Failed to connect to MQTT broker: {e}")
    
    def on_connect(self, client, userdata, flags, rc):
        """Callback when connected to MQTT broker"""
        if rc == 0:
            print("Successfully connected to MQTT broker")
            client.publish(TOPIC_STATUS, "online", retain=True)
        else:
            print(f"Failed to connect, return code {rc}")
    
    def on_disconnect(self, client, userdata, rc):
        """Callback when disconnected from MQTT broker"""
        if rc != 0:
            print("Unexpected disconnection. Reconnecting...")
    
    def read_motion_sensor(self):
        """Read PIR motion sensor"""
        if GPIO is None:
            return 0
        
        try:
            motion = GPIO.input(PIR_PIN)
            if motion != self.last_motion:
                self.mqtt_client.publish(TOPIC_MOTION, str(motion))
                print(f"Motion: {'Detected' if motion else 'Clear'}")
                self.last_motion = motion
            return motion
        except Exception as e:
            print(f"Error reading motion sensor: {e}")
            return 0
    
    def read_door_sensor(self):
        """Read magnetic door sensor"""
        if GPIO is None:
            return 0
        
        try:
            door = not GPIO.input(DOOR_PIN)  # Inverted with pull-up
            if door != self.last_door:
                self.mqtt_client.publish(TOPIC_DOOR, str(door))
                print(f"Door: {'Open' if door else 'Closed'}")
                self.last_door = door
            return door
        except Exception as e:
            print(f"Error reading door sensor: {e}")
            return 0
    
    def read_temperature_humidity(self):
        """Read DHT22 temperature and humidity sensor"""
        if self.dht_device is None:
            return None, None
        
        try:
            temperature = self.dht_device.temperature
            humidity = self.dht_device.humidity
            
            if temperature is not None and humidity is not None:
                self.mqtt_client.publish(TOPIC_TEMPERATURE, f"{temperature:.1f}")
                self.mqtt_client.publish(TOPIC_HUMIDITY, f"{humidity:.1f}")
                print(f"Temperature: {temperature:.1f}°C, Humidity: {humidity:.1f}%")
                return temperature, humidity
        except RuntimeError as e:
            # DHT sensors can occasionally fail to read
            print(f"DHT sensor read error: {e}")
        except Exception as e:
            print(f"Error reading DHT sensor: {e}")
        
        return None, None
    
    def read_smoke_sensor(self):
        """Read smoke/gas sensor"""
        if GPIO is None:
            return 0
        
        try:
            smoke = GPIO.input(SMOKE_PIN)
            self.mqtt_client.publish(TOPIC_SMOKE, str(smoke))
            if smoke:
                print("⚠️ SMOKE DETECTED!")
            return smoke
        except Exception as e:
            print(f"Error reading smoke sensor: {e}")
            return 0
    
    def read_all_sensors(self):
        """Read all sensors and publish data"""
        print("\n--- Reading Sensors ---")
        
        motion = self.read_motion_sensor()
        door = self.read_door_sensor()
        temp, humidity = self.read_temperature_humidity()
        smoke = self.read_smoke_sensor()
        
        # Create sensor data summary
        sensor_data = {
            'motion': motion,
            'door': 'Open' if door else 'Closed',
            'temperature': temp,
            'humidity': humidity,
            'smoke': smoke,
            'timestamp': time.strftime('%Y-%m-%d %H:%M:%S')
        }
        
        return sensor_data
    
    def run(self, interval=2):
        """Main loop - read sensors at specified interval"""
        print(f"Starting sensor monitoring (interval: {interval}s)")
        print("Press Ctrl+C to stop")
        
        try:
            while True:
                sensor_data = self.read_all_sensors()
                time.sleep(interval)
                
        except KeyboardInterrupt:
            print("\nStopping sensor monitoring...")
            self.cleanup()
    
    def cleanup(self):
        """Clean up resources"""
        if self.mqtt_client:
            self.mqtt_client.publish(TOPIC_STATUS, "offline", retain=True)
            self.mqtt_client.loop_stop()
            self.mqtt_client.disconnect()
        
        if GPIO:
            GPIO.cleanup()
        
        if self.dht_device:
            self.dht_device.exit()
        
        print("Cleanup complete")

# Simulation mode for testing without hardware
class SimulatedSensorNode(SecuritySensorNode):
    def __init__(self):
        self.mqtt_client = None
        self.setup_mqtt()
        print("Running in SIMULATION mode")
    
    def setup_gpio(self):
        pass
    
    def read_motion_sensor(self):
        import random
        motion = random.choice([0, 0, 0, 1])
        self.mqtt_client.publish(TOPIC_MOTION, str(motion))
        if motion:
            print("Motion: Detected")
        return motion
    
    def read_door_sensor(self):
        import random
        door = random.choice([0, 0, 0, 0, 1])
        self.mqtt_client.publish(TOPIC_DOOR, str(door))
        if door:
            print("Door: Open")
        return door
    
    def read_temperature_humidity(self):
        import random
        temp = round(random.uniform(18, 28), 1)
        humidity = round(random.uniform(40, 60), 1)
        self.mqtt_client.publish(TOPIC_TEMPERATURE, str(temp))
        self.mqtt_client.publish(TOPIC_HUMIDITY, str(humidity))
        print(f"Temperature: {temp}°C, Humidity: {humidity}%")
        return temp, humidity
    
    def read_smoke_sensor(self):
        import random
        smoke = random.choice([0] * 99 + [1])
        self.mqtt_client.publish(TOPIC_SMOKE, str(smoke))
        if smoke:
            print("⚠️ SMOKE DETECTED!")
        return smoke

if __name__ == "__main__":
    # Use simulated node if GPIO not available
    if GPIO is None:
        node = SimulatedSensorNode()
    else:
        node = SecuritySensorNode()
    
    # Start monitoring with 2-second interval
    node.run(interval=2)
