#include <Arduino.h>

int button1, button2, button3;
int pot1, pot2;

void setup() {
  Serial.begin(9600);
  pinMode(2, INPUT_PULLUP);
  pinMode(3, INPUT_PULLUP);
  pinMode(4, INPUT_PULLUP);
}

void loop() {
  readValue();
  sendValue();
  delay(50);
}

void readValue(){
  
  // Read buttons (pressed = 1)
  button1 = digitalRead(2) == LOW;
  button2 = digitalRead(3) == LOW;
  button3 = digitalRead(4) == LOW;

  // Read potentiometers
  pot1 = analogRead(A0);
  pot2 = analogRead(A1);
}

void sendValue(){
  
  // Send all values
  Serial.print(button1);
  Serial.print(",");
  Serial.print(button2);
  Serial.print(",");
  Serial.print(button3);
  Serial.print(",");
  Serial.print(pot1);
  Serial.print(",");
  Serial.println(pot2);
}
