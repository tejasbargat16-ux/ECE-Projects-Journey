const int LDR_PIN = A0;
const int LED_PIN = 9;

const int DARK_LEVEL  = 600;   // is se upar = dark (calibrate karna)
const int LIGHT_LEVEL = 500;   // is se neeche = bright
const bool INVERT = false;     // value ulti aaye to true kar dena

bool ledOn = false;

void setup() {
  pinMode(LED_PIN, OUTPUT);
  Serial.begin(9600);
}

void loop() {
  int raw = analogRead(LDR_PIN);
  int level = INVERT ? (1023 - raw) : raw;

  if (level > DARK_LEVEL) ledOn = true;        // dark -> ON
  else if (level < LIGHT_LEVEL) ledOn = false; // bright -> OFF

  digitalWrite(LED_PIN, ledOn ? HIGH : LOW);

  Serial.print("LDR: ");
  Serial.print(raw);
  Serial.print("  LED: ");
  Serial.println(ledOn ? "ON" : "OFF");
  delay(200);
}