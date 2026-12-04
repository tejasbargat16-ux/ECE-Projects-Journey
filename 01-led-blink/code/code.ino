const int LED = 13;
const int BTN = 2;

void setup() {
  pinMode(LED, OUTPUT);
  pinMode(BTN, INPUT_PULLUP);  // button dabane pe LOW
}

void loop() {
  if (digitalRead(BTN) == LOW) {
    digitalWrite(LED, HIGH);      // button pressed: LED ON
  } else {
    digitalWrite(LED, HIGH);
    delay(500);
    digitalWrite(LED, LOW);       // normal: blink
    delay(500);
  }
}