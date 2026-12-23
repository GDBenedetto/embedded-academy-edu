#include <Arduino.h>
#include <RH_ASK.h>

constexpr uint16_t BIT_RATE = 2000;
constexpr uint8_t RX_PIN = 17;
constexpr uint8_t TX_PIN = 18;
constexpr uint8_t PTT_PIN = 7;
constexpr uint32_t SEND_INTERVAL_MS = 2000;

constexpr uint8_t BUTTON1_PIN = 4;
constexpr uint8_t BUTTON2_PIN = 5;
constexpr uint8_t BUTTON3_PIN = 6;
constexpr uint8_t POT1_PIN = 1;
constexpr uint8_t POT2_PIN = 2;

RH_ASK driver(BIT_RATE, RX_PIN, TX_PIN, PTT_PIN);

int button1, button2, button3;
int pot1, pot2;

int lastButton1, lastButton2, lastButton3;
int lastPot1, lastPot2;
uint32_t lastSendTime = 0;
bool hasSentValue = false;

void setup() {
  Serial.begin(9600);
  pinMode(BUTTON1_PIN, INPUT_PULLUP);
  pinMode(BUTTON2_PIN, INPUT_PULLUP);
  pinMode(BUTTON3_PIN, INPUT_PULLUP);
  analogReadResolution(10);

  if (!driver.init()) {
    Serial.println("RadioHead init failed");
    while (true) {
      delay(1000);
    }
  }
}

void loop() {
  readValue();
  sendValue();
  delay(50);
}

void readValue() {
  button1 = digitalRead(BUTTON1_PIN) == LOW;
  button2 = digitalRead(BUTTON2_PIN) == LOW;
  button3 = digitalRead(BUTTON3_PIN) == LOW;

  pot1 = analogRead(POT1_PIN);
  pot2 = analogRead(POT2_PIN);
}

void sendValue() {
  const uint32_t now = millis();
  const bool valueChanged =
      !hasSentValue || button1 != lastButton1 || button2 != lastButton2 ||
      button3 != lastButton3 || pot1 != lastPot1 || pot2 != lastPot2;

  if (!valueChanged ||
      (hasSentValue && now - lastSendTime < SEND_INTERVAL_MS)) {
    return;
  }

  String data = String(button1) + "," + String(button2) + "," +
                String(button3) + "," + String(pot1) + "," + String(pot2);
  driver.send(reinterpret_cast<const uint8_t*>(data.c_str()),
              static_cast<uint8_t>(data.length()));
  driver.waitPacketSent();

  lastButton1 = button1;
  lastButton2 = button2;
  lastButton3 = button3;
  lastPot1 = pot1;
  lastPot2 = pot2;
  lastSendTime = millis();
  hasSentValue = true;
}
