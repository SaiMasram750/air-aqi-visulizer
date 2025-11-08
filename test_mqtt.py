"""
MQTT Test Script
Use this to test MQTT connectivity and publish test sensor data
"""

import paho.mqtt.client as mqtt
import time
import random
import json

# Configuration
BROKER = "broker.hivemq.com"  # Free public broker for testing
PORT = 1883
CLIENT_ID = "TestClient_" + str(random.randint(1000, 9999))

# Topics
TOPICS = {
    'motion': 'home/sensors/motion',
    'door': 'home/sensors/door',
    'temperature': 'home/sensors/temperature',
    'smoke': 'home/sensors/smoke',
    'humidity': 'home/sensors/humidity'
}

def on_connect(client, userdata, flags, rc):
    """Callback when connected"""
    if rc == 0:
        print(f"✅ Connected to MQTT broker: {BROKER}")
        print(f"Client ID: {CLIENT_ID}")
    else:
        print(f"❌ Connection failed with code {rc}")

def on_publish(client, userdata, mid):
    """Callback when message is published"""
    print(f"📤 Message {mid} published")

def on_disconnect(client, userdata, rc):
    """Callback when disconnected"""
    if rc != 0:
        print(f"⚠️ Unexpected disconnection (code {rc})")

def generate_test_data():
    """Generate realistic test sensor data"""
    return {
        'motion': random.choice([0, 0, 0, 1]),  # 25% chance of motion
        'door': random.choice([0, 0, 0, 0, 1]),  # 20% chance door open
        'temperature': round(random.uniform(18, 28), 1),
        'smoke': random.choice([0] * 99 + [1]),  # 1% chance of smoke
        'humidity': round(random.uniform(40, 60), 1)
    }

def publish_test_data(client, count=10, interval=2):
    """Publish test data multiple times"""
    print(f"\n📊 Publishing {count} test messages (interval: {interval}s)")
    print("=" * 60)
    
    for i in range(count):
        data = generate_test_data()
        
        print(f"\n[{i+1}/{count}] Publishing sensor data:")
        
        # Publish each sensor value
        for sensor, value in data.items():
            topic = TOPICS[sensor]
            payload = str(value)
            result = client.publish(topic, payload)
            
            # Format output
            if sensor == 'motion':
                status = "🚶 DETECTED" if value == 1 else "✓ Clear"
            elif sensor == 'door':
                status = "🚪 OPEN" if value == 1 else "✓ Closed"
            elif sensor == 'temperature':
                status = f"🌡️ {value}°C"
            elif sensor == 'smoke':
                status = "🔥 DETECTED!" if value == 1 else "✓ Clear"
            elif sensor == 'humidity':
                status = f"💧 {value}%"
            else:
                status = str(value)
            
            print(f"  {sensor:12} → {topic:30} = {status}")
        
        if i < count - 1:
            time.sleep(interval)
    
    print("\n" + "=" * 60)
    print("✅ Test data publishing complete!")

def subscribe_and_listen(client, duration=30):
    """Subscribe to topics and listen for messages"""
    print(f"\n👂 Subscribing to all sensor topics for {duration} seconds...")
    print("=" * 60)
    
    def on_message(client, userdata, msg):
        """Callback for received messages"""
        print(f"📥 {msg.topic}: {msg.payload.decode()}")
    
    client.on_message = on_message
    
    # Subscribe to all topics
    for topic in TOPICS.values():
        client.subscribe(topic)
        print(f"✓ Subscribed to {topic}")
    
    print(f"\nListening for {duration} seconds... (Press Ctrl+C to stop)")
    print("-" * 60)
    
    try:
        time.sleep(duration)
    except KeyboardInterrupt:
        print("\n\n⚠️ Interrupted by user")
    
    print("-" * 60)
    print("✅ Listening complete!")

def main():
    """Main test function"""
    print("=" * 60)
    print("🧪 MQTT Test Script for Home Security IoT System")
    print("=" * 60)
    
    # Create MQTT client
    client = mqtt.Client(CLIENT_ID)
    client.on_connect = on_connect
    client.on_publish = on_publish
    client.on_disconnect = on_disconnect
    
    try:
        # Connect to broker
        print(f"\n🔌 Connecting to {BROKER}:{PORT}...")
        client.connect(BROKER, PORT, 60)
        client.loop_start()
        
        # Wait for connection
        time.sleep(2)
        
        # Menu
        while True:
            print("\n" + "=" * 60)
            print("Select test mode:")
            print("1. Publish test data (10 messages)")
            print("2. Publish continuous data (until stopped)")
            print("3. Subscribe and listen for messages")
            print("4. Publish single message")
            print("5. Exit")
            print("=" * 60)
            
            choice = input("\nEnter choice (1-5): ").strip()
            
            if choice == '1':
                publish_test_data(client, count=10, interval=2)
            
            elif choice == '2':
                print("\n📊 Publishing continuous data (Press Ctrl+C to stop)")
                print("=" * 60)
                try:
                    i = 0
                    while True:
                        i += 1
                        data = generate_test_data()
                        print(f"\n[{i}] Publishing...")
                        for sensor, value in data.items():
                            client.publish(TOPICS[sensor], str(value))
                        time.sleep(2)
                except KeyboardInterrupt:
                    print("\n\n⚠️ Stopped by user")
            
            elif choice == '3':
                subscribe_and_listen(client, duration=30)
            
            elif choice == '4':
                print("\n📤 Publishing single test message...")
                data = generate_test_data()
                for sensor, value in data.items():
                    client.publish(TOPICS[sensor], str(value))
                    print(f"✓ {sensor}: {value}")
            
            elif choice == '5':
                print("\n👋 Exiting...")
                break
            
            else:
                print("❌ Invalid choice. Please enter 1-5.")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
    
    finally:
        # Cleanup
        print("\n🧹 Cleaning up...")
        client.loop_stop()
        client.disconnect()
        print("✅ Disconnected from broker")
        print("\n" + "=" * 60)
        print("Test complete!")
        print("=" * 60)

if __name__ == "__main__":
    main()
