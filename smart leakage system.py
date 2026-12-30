// Smart Water Leakage Detection System
// Compatible with Arduino Uno / Nano / ESP32

const int WATER_SENSOR_PIN = A0;   // Analog pin connected to water/moisture sensor
const int BUZZER_PIN       = 8;    // Digital pin for active buzzer
const int LED_PIN          = 9;    // Digital pin for alert LED
const int RELAY_PIN        = 10;   // Optional: Relay pin to shut off solenoid valve

// Adjust this threshold after testing your sensor in dry vs wet conditions
// Higher value = more water detected (for standard analog rain/water sensors)
const int LEAK_THRESHOLD   = 400;

void setup() {
  Serial.begin(9600);

  pinMode(BUZZER_PIN, OUTPUT);
  pinMode(LED_PIN, OUTPUT);
  pinMode(RELAY_PIN, OUTPUT);

  // Default safe state: alarm off, valve open
  digitalWrite(BUZZER_PIN, LOW);
  digitalWrite(LED_PIN, LOW);
  digitalWrite(RELAY_PIN, LOW); // Change to HIGH if your relay is active-LOW

  Serial.println("Smart Water Leakage Detection System Initialized");
}

void loop() {
  int sensorValue = analogRead(WATER_SENSOR_PIN);

  Serial.print("Sensor Value: ");
  Serial.print(sensorValue);

  if (sensorValue >= LEAK_THRESHOLD) {
    Serial.println(" | STATUS: LEAK DETECTED! Alarm ON, Valve SHUTOFF");
    digitalWrite(BUZZER_PIN, HIGH);
    digitalWrite(LED_PIN, HIGH);
    digitalWrite(RELAY_PIN, HIGH); // Close valve / trigger relay
  } else {
    Serial.println(" | STATUS: NORMAL");
    digitalWrite(BUZZER_PIN, LOW);
    digitalWrite(LED_PIN, LOW);
    digitalWrite(RELAY_PIN, LOW);  // Keep valve open
  }

  delay(1000); // Check every 1 second
}
