#include <DHT.h>
#include <Wire.h>
#include <LiquidCrystal_I2C.h>

#define DHTPIN 2
#define DHTTYPE DHT11

DHT dht(DHTPIN, DHTTYPE);
LiquidCrystal_I2C lcd(0x27, 16, 2);   // address 0x27 (kabhi 0x3F hota hai)

void setup() {
  Serial.begin(9600);
  dht.begin();
  lcd.init();
  lcd.backlight();
  lcd.setCursor(0, 0);
  lcd.print("Temp Monitor");
  delay(1500);
  lcd.clear();
}

void loop() {
  float t = dht.readTemperature();   // Celsius
  float h = dht.readHumidity();

  if (isnan(t) || isnan(h)) {
    lcd.setCursor(0, 0);
    lcd.print("Sensor error!   ");
    Serial.println("DHT read failed");
  } else {
    lcd.setCursor(0, 0);
    lcd.print("Temp: ");
    lcd.print(t, 1);
    lcd.print((char)223);            // degree symbol
    lcd.print("C  ");

    lcd.setCursor(0, 1);
    lcd.print("Hum : ");
    lcd.print(h, 0);
    lcd.print("%    ");

    Serial.print("T: "); Serial.print(t);
    Serial.print(" C  H: "); Serial.print(h); Serial.println(" %");
  }
  delay(2000);   // DHT11 ko ~1-2 s chahiye
}