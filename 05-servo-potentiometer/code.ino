#include <Servo.h>
#include <Wire.h>
#include <LiquidCrystal_I2C.h>

const int POT_PIN   = A0;
const int SERVO_PIN = 9;

Servo myServo;
LiquidCrystal_I2C lcd(0x27, 16, 2);

int lastAngle = -1;

void setup() {
  myServo.attach(SERVO_PIN);
  Serial.begin(9600);
  lcd.init();
  lcd.backlight();
  lcd.setCursor(0, 0);
  lcd.print("Servo Control");
}

void loop() {
  int raw   = analogRead(POT_PIN);          // 0 - 1023
  int angle = map(raw, 0, 1023, 0, 180);    // 0 - 180 degrees

  if (abs(angle - lastAngle) >= 1) {        // sirf badalne par update
    myServo.write(angle);
    lastAngle = angle;

    lcd.setCursor(0, 1);
    lcd.print("Angle: ");
    lcd.print(angle);
    lcd.print((char)223);
    lcd.print("   ");

    Serial.print("ADC: ");
    Serial.print(raw);
    Serial.print("  Angle: ");
    Serial.println(angle);
  }
  delay(15);   // servo ko move karne ka time
}