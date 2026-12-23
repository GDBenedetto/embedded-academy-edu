// /dev/cu.usbmodem21301 Serial Port (USB)
// /dev/cu.usbmodem5D4E3091591 Serial Port (U
#include <RH_ASK.h>
#include <SPI.h>

// RF configuration
const uint8_t RF_RX_PIN  = 16;  // Unused on sender
const uint8_t RF_TX_PIN  = 7;   // alternative 15
const uint8_t RF_PTT_PIN = 17;  // Unused output

RH_ASK driver(2000, RF_RX_PIN, RF_TX_PIN, RF_PTT_PIN);

// Buttons
const int BUTTON1_PIN = 4;
const int BUTTON2_PIN = 5;
const int BUTTON3_PIN = 6;

// Potentiometers
const int POT1_PIN = 1;
const int POT2_PIN = 2;

// Transmission interval
const unsigned long SEND_INTERVAL = 1000;
unsigned long lastSend = 0;

void setup() {

  Serial.begin(115200);

  // Buttons
  pinMode(BUTTON1_PIN, INPUT_PULLUP);
  pinMode(BUTTON2_PIN, INPUT_PULLUP);
  pinMode(BUTTON3_PIN, INPUT_PULLUP);

  // ADC resolution
  analogReadResolution(12);

  // Initialize RF transmitter
  if (!driver.init()) {
    Serial.println("RF initialization failed!");
    while (true) delay(1000);
  }

  Serial.println("RF transmitter ready.");
}

void loop() {

  if (millis() - lastSend >= SEND_INTERVAL) {
Serial.println("RF transmitter ready.");
    lastSend = millis();

    // Read buttons
    int button1 = digitalRead(BUTTON1_PIN);
    int button2 = digitalRead(BUTTON2_PIN);
    int button3 = digitalRead(BUTTON3_PIN);

    // Read potentiometers
    int pot1 = analogRead(POT1_PIN);
    int pot2 = analogRead(POT2_PIN);

    // Create CSV message
    char message[32];

    snprintf(message, sizeof(message),
             "%d,%d,%d,%d,%d",
             button1, button2, button3, pot1, pot2);

    // Send RF message
    driver.send((const uint8_t *)message, strlen(message));
    driver.waitPacketSent();

    Serial.println(message);
  }
}
