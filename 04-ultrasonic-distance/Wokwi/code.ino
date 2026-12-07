#include <Wire.h>
#include <LiquidCrystal_I2C.h>

const int TRIG = 9;
const int ECHO = 10;
const int BUZZER = 8;
const float ALERT_CM = 20.0;     // is se kareeb = buzzer

LiquidCrystal_I2C lcd(0x27, 16, 2);

float readDistanceCm() {
  digitalWrite(TRIG, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG, HIGH);      // 10 us trigger pulse
  delayMicroseconds(10);
  digitalWrite(TRIG, LOW);

  long duration = pulseIn(ECHO, HIGH, 30000);  // timeout 30 ms (~5 m)
  if (duration == 0) return -1;                // no echo
  return duration * 0.0343 / 2.0;              // speed of sound 343 m/s
}

void setup() {
  pinMode(TRIG, OUTPUT);
  pinMode(ECHO, INPUT);
  pinMode(BUZZER, OUTPUT);
  Serial.begin(9600);
  lcd.init();
  lcd.backlight();
  lcd.setCursor(0, 0);
  lcd.print("Distance Meter");
  delay(1500);
  lcd.clear();
}

void loop() {
  float d = readDistanceCm();

  lcd.setCursor(0, 0);
  lcd.print("Distance:       ");
  lcd.setCursor(0, 1);

  if (d < 0 || d > 400) {
    lcd.print("Out of range    ");
    noTone(BUZZER);
    Serial.println("Out of range");
  } else {
    lcd.print(d, 1);
    lcd.print(" cm       ");
    Serial.print(d, 1);
    Serial.println(" cm");

    if (d < ALERT_CM) tone(BUZZER, 1000);
    else noTone(BUZZER);
  }
  delay(200);
}