#include <Arduino.h>

int button1, button2, button3;
int pot1, pot2;

void setup() {
  Serial.begin(9600);
}

void loop() {
  readString();
  printValues();
}

void readString() {

  if (Serial.available() > 0) {

    String data = Serial.readStringUntil('\n');
    
    int comma1 = data.indexOf(',');              // comma1 = 1
    int comma2 = data.indexOf(',', comma1 + 1);  // comma2 = 3
    int comma3 = data.indexOf(',', comma2 + 1);  // comma3 = 5
    int comma4 = data.indexOf(',', comma3 + 1);  // comma4 = 7-10
    
    if (comma1 >= 0 && comma2 >= 0 && comma3 >= 0 && comma4 >= 0) {

      button1 = data.substring(0, comma1).toInt();
      button2 = data.substring(comma1 + 1, comma2).toInt();
      button3 = data.substring(comma2 + 1, comma3).toInt();
      pot1 = data.substring(comma3 + 1, comma4).toInt();
      pot2 = data.substring(comma4 + 1).toInt();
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
