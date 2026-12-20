# Embedded Systems
## Grundlagen, Hardware, Software und Kommunikation

### Part I – Fundamentals

1. Introduction to Embedded Systems
   - Definition and Characteristics
   - Applications and Examples
   - Microprocessor vs. Microcontroller
   - Embedded System Architecture

2. Electronics and Hardware Fundamentals
   - Voltage, Current and Resistance
   - Electrical Circuits
   - Analog and Digital Signals
   - Electronic Components
   - Pull-up and Pull-down Resistors

### Part II – Embedded Hardware

3. Microcontroller Architecture
   - CPU, Memory and Registers
   - GPIO
   - Timers and Counters
   - Interrupts
   - Clock Systems
4. Input and Output (I/O)
   - Digital Input and Output
   - Analog Input (ADC)
   - Analog Output (DAC)
   - PWM
   - Signal Conditioning
   - Voltage Levels and Logic Compatibility
5. Sensors and Transducers
   - Introduction to Sensors
   - Physical Measurement Principles
   - Digital Sensors
   - Analog Sensors
   - Environmental Sensors
   - Motion and Position Sensors
   - Optical and Acoustic Sensors
   - Sensor Calibration and Accuracy
6. Actuators
   - Introduction to Actuators
   - LEDs and Displays
   - DC Motors
   - Servo Motors
   - Stepper Motors
   - Relays and Solenoids
   - Motor Drivers and Power Electronics

### Part III – Communication

7. Communication Interfaces
   - UART
   - I²C
   - SPI
   - CAN
   - Serial vs. Parallel Communication
8. Wireless Communication
   - 433 MHz RF Transmitter and Receiver
      - ASK / OOK Modulation
      - Wireless Data Transmission
      - Antennas and Transmission Range
   - Wi-Fi
   - Bluetooth / BLE
   - ESP-NOW
   - MQTT
   - Internet of Things (IoT)

### Part IV – Embedded Software

9. Programming Fundamentals
   - C/C++ Fundamentals
   - Variables and Data Types
   - Operators and Conditions
   - Loops
   - Functions
   - Arrays and Strings
   - Pointers and References
   - Object-Oriented Programming
10. Embedded Programming
    - Arduino Framework
    - setup() and loop()
    - GPIO Programming
    - Hardware Libraries
    - Interrupt Handling
    - Non-blocking Programming
    - State Machines

### Part V – System Design and Applications

11. Embedded System Design
    - System Architecture
    - Hardware and Software Integration
    - Control Systems
    - Open-loop and Closed-loop Systems
    - Real-Time Concepts
12. Debugging and Testing
    - Serial Debugging
    - Hardware Testing
    - Software Debugging
    - Troubleshooting
13. Practical Projects
    - Environmental Monitoring
    - Smart Home
    - Robotics
    - Industrial Automation
    - IoT Applications


## Sensors and Actuators

## 1. Sensors (Input)

Sensors detect physical or chemical quantities and convert them into electrical signals.

### 1.1 Environmental Sensors

| Category | Components |
|---|---|
| Temperature | DS18B20, NTC, DHT11, DHT22 |
| Humidity | DHT22, SHT31, BME280 |
| Air Pressure | BMP180, BMP280, BME280 |
| Gas and Air Quality | MQ-2, MQ-135, CCS811, SGP30 |
| Light Intensity | LDR, BH1750, TSL2561 |
| UV Radiation | GUVA-S12SD |

### 1.2 Motion and Position Sensors

| Category | Components |
|---|---|
| Distance | HC-SR04, VL53L0X, Sharp IR |
| Motion Detection | HC-SR501 (PIR), RCWL-0516 |
| Acceleration | MPU6050, ADXL345 |
| Orientation | MPU9250, BNO055 |
| Rotation | KY-040 Rotary Encoder, AS5600 |
| Magnetic Field | A3144, KY-003, QMC5883L |
| Position | Potentiometer, Magnetic Encoder |

### 1.3 Electrical and Mechanical Sensors

| Category | Components |
|---|---|
| Force | FSR |
| Weight | Load Cell + HX711 |
| Pressure | Pressure Sensors |
| Liquid Level | Float Switch, Capacitive Level Sensor |
| Water Detection | Water Leak Sensor |
| Soil Moisture | Capacitive Soil Moisture Sensor |
| Rain | Rain Sensor |
| Wind Speed | Anemometer |

### 1.4 Acoustic and Optical Sensors

| Category | Components |
|---|---|
| Sound | MAX4466, INMP441 |
| Infrared | VS1838B IR Receiver |
| Color | TCS34725 |
| Optical Detection | Light Barrier, IR Sensor |
| Camera | ESP32-CAM |

---

## 2. Actuators (Output)

Actuators convert electrical signals into physical actions.

### 2.1 Electromechanical Actuators

| Category | Components |
|---|---|
| Servo Motors | SG90, MG996R |
| Stepper Motors | 28BYJ-48, NEMA 17 |
| DC Motors | DC Motor, Geared Motor |
| Electromagnetic Actuators | Relay, Solenoid, Solenoid Valve |

### 2.2 Optical Actuators

| Category | Components |
|---|---|
| LEDs | Single LED, RGB LED |
| Addressable LEDs | WS2812B (NeoPixel) |
| LED Strips | RGB LED Strip |
| LCD Displays | LCD 16x2 |
| OLED Displays | OLED 128x64 |
| TFT Displays | TFT Display |
| E-Paper | E-Paper Display |

### 2.3 Acoustic Actuators

| Category | Components |
|---|---|
| Signal Generators | Active Buzzer, Passive Buzzer |
| Sound Output | Piezo Speaker, Speaker |
| Audio Amplifiers | MAX98357A |

### 2.4 Thermal and Fluidic Actuators

| Category | Components |
|---|---|
| Heating | Heating Element, Heating Mat |
| Cooling | Peltier Element, Fan |
| Fluid Control | Water Pump |
| Pneumatic / Hydraulic Control | Solenoid Valve |

---

## 3. Communication Interfaces

| Interface | Typical Sensors | Typical Actuators |
|---|---|---|
| Digital GPIO | Buttons, PIR, Limit Switch | LEDs, Relays, Buzzers |
| Analog / ADC | LDR, Potentiometer, FSR | - |
| PWM | - | Servo, LED Dimming, Motor Control |
| I2C | BME280, BH1750, MPU6050 | OLED, LCD |
| SPI | RFID, SD Card, Sensors | TFT Display |
| UART | GPS, RFID Modules | External Controllers |

---

## 4. Important Technical Considerations

- **Voltage Levels:** ESP32 GPIO operates at 3.3 V and is not 5 V tolerant.
- **Driver Circuits:** Motors, pumps, relays and high-power LEDs require suitable driver circuits.
- **External Power:** High-current actuators often need a separate power supply.
- **Communication:** Sensors and actuators may use GPIO, ADC, PWM, I2C, SPI or UART.

## 5. Basic Embedded System Principle

A typical embedded system follows this principle:

**Sensor → Microcontroller (Processing) → Actuator**

---

## Wo werden die einzelnen Komponenten behandelt?

- Die Zuordnung würde ich folgendermaßen vornehmen:

| Komponenten             | Hauptkapitel | 
|------------------------ |----------------------| 
| Taster, Schalter	      | 4 – Input and Output | 
| Potentiometer, LDR	  | 4 und 5 | 
| DHT22, BME280	          | 5 – Sensors | 
| HC-SR04, PIR	          | 5 – Sensors | 
| MPU6050, Encoder	      | 5 – Sensors | 
| LEDs, Buzzer	          | 6 – Actuators | 
| Servomotoren	          | 6 – Actuators | 
| DC- und Schrittmotoren  | 6 – Actuators | 
| Relais, Magnetventile	  | 6 – Actuators | 
| LCD, OLED	              | 6 – Actuators | 
| I²C-, SPI-, UART-Module | 7 – Communication | 
