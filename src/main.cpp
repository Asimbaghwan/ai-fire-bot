#include <Arduino.h>

// Fire Bot wiring:
// - Flame sensor digital output -> GPIO 2 (D2)
// - Buzzer -> GPIO 3 (D3)
// - Status LED -> GPIO 4 (D4)
// - Left motor enable / direction -> GPIO 5 (D5)
// - Right motor enable / direction -> GPIO 6 (D6)

const uint8_t FLAME_SENSOR_PIN = 2;
const uint8_t BUZZER_PIN = 3;
const uint8_t STATUS_LED_PIN = 4;
const uint8_t LEFT_MOTOR_PIN = 5;
const uint8_t RIGHT_MOTOR_PIN = 6;

const unsigned long ALARM_INTERVAL_MS = 200;
unsigned long lastAlarmToggle = 0;
bool alarmOn = false;

void setup() {
  Serial.begin(115200);
  delay(100);
  Serial.println("Fire Bot starting...");

  pinMode(FLAME_SENSOR_PIN, INPUT_PULLUP);
  pinMode(BUZZER_PIN, OUTPUT);
  pinMode(STATUS_LED_PIN, OUTPUT);
  pinMode(LEFT_MOTOR_PIN, OUTPUT);
  pinMode(RIGHT_MOTOR_PIN, OUTPUT);

  digitalWrite(BUZZER_PIN, LOW);
  digitalWrite(STATUS_LED_PIN, LOW);
  digitalWrite(LEFT_MOTOR_PIN, LOW);
  digitalWrite(RIGHT_MOTOR_PIN, LOW);
}

bool fireDetected() {
  // Most flame sensors output LOW when fire is detected.
  return digitalRead(FLAME_SENSOR_PIN) == LOW;
}

void driveForward() {
  digitalWrite(LEFT_MOTOR_PIN, HIGH);
  digitalWrite(RIGHT_MOTOR_PIN, HIGH);
}

void stopMovement() {
  digitalWrite(LEFT_MOTOR_PIN, LOW);
  digitalWrite(RIGHT_MOTOR_PIN, LOW);
}

void updateAlarm(bool enabled) {
  if (!enabled) {
    alarmOn = false;
    digitalWrite(BUZZER_PIN, LOW);
    digitalWrite(STATUS_LED_PIN, LOW);
    return;
  }

  unsigned long now = millis();
  if (now - lastAlarmToggle >= ALARM_INTERVAL_MS) {
    lastAlarmToggle = now;
    alarmOn = !alarmOn;
    digitalWrite(BUZZER_PIN, alarmOn ? HIGH : LOW);
    digitalWrite(STATUS_LED_PIN, alarmOn ? HIGH : LOW);
  }
}

void loop() {
  bool fire = fireDetected();

  if (fire) {
    stopMovement();
    updateAlarm(true);
    Serial.println("Fire detected! Stopping bot and sounding alarm.");
  } else {
    driveForward();
    updateAlarm(false);
    Serial.println("No fire detected. Moving forward.");
  }

  delay(100);
}
