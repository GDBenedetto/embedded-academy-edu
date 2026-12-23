
#include <RH_ASK.h>
#include <SPI.h>
#include <stdio.h>

// RF configuration
const uint8_t RF_RX_PIN  = 16;
const uint8_t RF_TX_PIN  = 15;  // Unused on receiver
const uint8_t RF_PTT_PIN = 17;  // Unused output

RH_ASK driver(2000, RF_RX_PIN, RF_TX_PIN, RF_PTT_PIN);

// Received message
char message[RH_ASK_MAX_MESSAGE_LEN + 1];

// Received values
int button1, button2, button3;
int pot1, pot2;

void setup() {

  Serial.begin(115200);

  // Initialize RF receiver
  if (!driver.init()) {
    Serial.println("RF initialization failed!");
    while (true) delay(1000);
  }

  Serial.println("RF receiver ready.");
}

void loop() {

  uint8_t length = RH_ASK_MAX_MESSAGE_LEN;

  // Receive RF message
  if (driver.recv((uint8_t *)message, &length)) {

    // Terminate received string
    message[length] = '\0';

    // Extract CSV values
    if (sscanf(message, "%d,%d,%d,%d,%d",
               &button1, &button2, &button3,
               &pot1, &pot2) == 5) {

      // Display received values
      Serial.printf(
        "Button1: %d | Button2: %d | Button3: %d | Pot1: %d | Pot2: %d\n",
        button1, button2, button3, pot1, pot2
      );

    } else {
      Serial.print("Invalid CSV: ");
      Serial.println(message);
    }
  }
}
