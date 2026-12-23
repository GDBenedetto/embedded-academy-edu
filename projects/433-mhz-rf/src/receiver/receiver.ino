#include <Arduino.h>
#include <RH_ASK.h>

constexpr uint16_t BIT_RATE = 2000;
constexpr uint8_t RX_PIN = 17;
constexpr uint8_t TX_PIN = 18;
constexpr uint8_t PTT_PIN = 7;

RH_ASK driver(BIT_RATE, RX_PIN, TX_PIN, PTT_PIN);

int button1, button2, button3;
int pot1, pot2;

void setup() {
  Serial.begin(9600);

  if (!driver.init()) {
    Serial.println("RadioHead init failed");
    while (true) {
      delay(1000);
    }
  }
}

void loop() {
  readString();
}

void readString() {
  uint8_t buffer[RH_ASK_MAX_MESSAGE_LEN];
  uint8_t length = RH_ASK_MAX_MESSAGE_LEN;

  if (driver.recv(buffer, &length)) {
    String data;
    data.reserve(length);
    for (uint8_t i = 0; i < length; ++i) {
      data += static_cast<char>(buffer[i]);
    }

    int comma1 = data.indexOf(',');
    int comma2 = data.indexOf(',', comma1 + 1);
    int comma3 = data.indexOf(',', comma2 + 1);
    int comma4 = data.indexOf(',', comma3 + 1);

    if (comma1 >= 0 && comma2 >= 0 && comma3 >= 0 && comma4 >= 0) {
      button1 = data.substring(0, comma1).toInt();
      button2 = data.substring(comma1 + 1, comma2).toInt();
      button3 = data.substring(comma2 + 1, comma3).toInt();
      pot1 = data.substring(comma3 + 1, comma4).toInt();
      pot2 = data.substring(comma4 + 1).toInt();

      printValues();
    }
  }
}

void printValues() {
  Serial.print("Buttons: ");
  Serial.print(button1);
  Serial.print(" ");
  Serial.print(button2);
  Serial.print(" ");
  Serial.println(button3);

  Serial.print("Potentiometers: ");
  Serial.print(pot1);
  Serial.print(" ");
  Serial.println(pot2);
}
