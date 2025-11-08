/*
 * ESP32 Home Security Sensor Node
 * Reads sensors and publishes data via MQTT
 * 
 * Hardware connections:
 * - PIR Motion Sensor: GPIO 13
 * - Door Sensor: GPIO 12
 * - DHT22 Temp/Humidity: GPIO 14
 * - MQ-2 Smoke Sensor: GPIO 34 (analog)
 */

#include <WiFi.h>
#include <PubSubClient.h>
#include <DHT.h>

// WiFi credentials
const char* ssid = "YOUR_WIFI_SSID";
const char* password = "YOUR_WIFI_PASSWORD";

// MQTT Broker
const char* mqtt_server = "broker.hivemq.com";
const int mqtt_port = 1883;
const char* mqtt_client_id = "ESP32_SecurityNode_1";

// Sensor pins
#define PIR_PIN 13
#define DOOR_PIN 12
#define DHT_PIN 14
#define SMOKE_PIN 34

// DHT sensor setup
#define DHT_TYPE DHT22
DHT dht(DHT_PIN, DHT_TYPE);

// MQTT topics
const char* topic_motion = "home/sensors/motion";
const char* topic_door = "home/sensors/door";
const char* topic_temperature = "home/sensors/temperature";
const char* topic_humidity = "home/sensors/humidity";
const char* topic_smoke = "home/sensors/smoke";
const char* topic_status = "home/sensors/status";

// WiFi and MQTT clients
WiFiClient espClient;
PubSubClient client(espClient);

// Timing variables
unsigned long lastMsg = 0;
const long interval = 2000; // Send data every 2 seconds

// Sensor state tracking
int lastMotionState = 0;
int lastDoorState = 0;

void setup() {
  Serial.begin(115200);
  
  // Initialize sensor pins
  pinMode(PIR_PIN, INPUT);
  pinMode(DOOR_PIN, INPUT_PULLUP);
  pinMode(SMOKE_PIN, INPUT);
  
  // Initialize DHT sensor
  dht.begin();
  
  // Connect to WiFi
  setup_wifi();
  
  // Configure MQTT
  client.setServer(mqtt_server, mqtt_port);
  client.setCallback(callback);
  
  Serial.println("ESP32 Security Node initialized");
}

void setup_wifi() {
  delay(10);
  Serial.println();
  Serial.print("Connecting to ");
  Serial.println(ssid);
  
  WiFi.begin(ssid, password);
  
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  
  Serial.println("");
  Serial.println("WiFi connected");
  Serial.println("IP address: ");
  Serial.println(WiFi.localIP());
}

void callback(char* topic, byte* payload, unsigned int length) {
  // Handle incoming MQTT messages (if needed)
  Serial.print("Message arrived [");
  Serial.print(topic);
  Serial.print("] ");
  for (int i = 0; i < length; i++) {
    Serial.print((char)payload[i]);
  }
  Serial.println();
}

void reconnect() {
  // Loop until we're reconnected
  while (!client.connected()) {
    Serial.print("Attempting MQTT connection...");
    
    if (client.connect(mqtt_client_id)) {
      Serial.println("connected");
      // Publish online status
      client.publish(topic_status, "online");
      // Subscribe to control topics if needed
      // client.subscribe("home/control/#");
    } else {
      Serial.print("failed, rc=");
      Serial.print(client.state());
      Serial.println(" try again in 5 seconds");
      delay(5000);
    }
  }
}

void readAndPublishSensors() {
  // Read motion sensor
  int motionState = digitalRead(PIR_PIN);
  if (motionState != lastMotionState) {
    client.publish(topic_motion, motionState ? "1" : "0");
    Serial.print("Motion: ");
    Serial.println(motionState ? "Detected" : "Clear");
    lastMotionState = motionState;
  }
  
  // Read door sensor (inverted logic with pullup)
  int doorState = !digitalRead(DOOR_PIN);
  if (doorState != lastDoorState) {
    client.publish(topic_door, doorState ? "1" : "0");
    Serial.print("Door: ");
    Serial.println(doorState ? "Open" : "Closed");
    lastDoorState = doorState;
  }
  
  // Read temperature and humidity
  float temperature = dht.readTemperature();
  float humidity = dht.readHumidity();
  
  if (!isnan(temperature) && !isnan(humidity)) {
    char tempStr[8];
    char humStr[8];
    dtostrf(temperature, 4, 1, tempStr);
    dtostrf(humidity, 4, 1, humStr);
    
    client.publish(topic_temperature, tempStr);
    client.publish(topic_humidity, humStr);
    
    Serial.print("Temperature: ");
    Serial.print(temperature);
    Serial.print("°C, Humidity: ");
    Serial.print(humidity);
    Serial.println("%");
  } else {
    Serial.println("Failed to read DHT sensor");
  }
  
  // Read smoke sensor (analog)
  int smokeValue = analogRead(SMOKE_PIN);
  int smokeDetected = (smokeValue > 1000) ? 1 : 0; // Threshold may need adjustment
  client.publish(topic_smoke, smokeDetected ? "1" : "0");
  
  Serial.print("Smoke sensor value: ");
  Serial.print(smokeValue);
  Serial.print(" - ");
  Serial.println(smokeDetected ? "SMOKE DETECTED!" : "Clear");
}

void loop() {
  // Ensure MQTT connection
  if (!client.connected()) {
    reconnect();
  }
  client.loop();
  
  // Read and publish sensor data at intervals
  unsigned long now = millis();
  if (now - lastMsg > interval) {
    lastMsg = now;
    readAndPublishSensors();
  }
}
