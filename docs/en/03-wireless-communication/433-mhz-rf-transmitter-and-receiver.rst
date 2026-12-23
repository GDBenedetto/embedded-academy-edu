.. _wc-433-mhz-rf-transmitter-and-receiver:

433 MHz RF Transmitter and Receiver
===================================

.. rubric:: Learning objectives

- Explain ASK/OOK modulation used by 433-MHz modules.
- Assign the pins of a transmitter and receiver.
- Safely connect both modules to an Arduino Uno or ESP32.
- Use RadioHead to send and receive text messages.

Overview
--------

A 433-MHz set transmits data wirelessly from one microcontroller to another.
It consists of a **transmitter** and a **receiver**, normally operating at
433.92 MHz. The modules require only a few connections. Typical uses include
remote controls, weather and temperature sensors, and door contacts.

The modules have important limitations:

- The wiring described here provides no acknowledgement (ACK). The transmitter
  does not know whether a message arrived.
- The modules provide no encryption. A suitable receiver within range can
  generally capture or record the transmission.
- They are not suitable for safety-critical uses such as door locks or alarms.
- Range depends strongly on the antenna and surroundings.

.. note::

   The 433.05 to 434.79 MHz range is an ISM band in Europe. Local rules limit
   transmit power and airtime. Check the regulations in your country before
   operating the modules.

Concepts
--------

ASK/OOK modulation
~~~~~~~~~~~~~~~~~~

The modules transmit data using **ASK** (*Amplitude Shift Keying*). The
transmitter switches the amplitude of a radio carrier between two states.
The simplest form is **OOK** (*On-Off Keying*): for a 1 it sends the carrier;
for a 0 it sends nothing.

.. list-table::
   :header-rows: 1

   * - Sender DATA
     - Carrier
     - Receiver DATA
   * - HIGH (1)
     - on
     - HIGH (1)
   * - LOW (0)
     - off
     - LOW (0)

The transmitter behaves like a switch for the radio carrier. The
microcontroller determines the bit timing. The receiver outputs the
demodulated signal from its DATA pin.

The modules
~~~~~~~~~~~

The set contains two boards. Values below come from supplier information and
may vary between modules and operating conditions.

.. list-table::
   :header-rows: 1

   * - Property
     - Transmitter
     - Receiver
   * - Frequency
     - 433.92 MHz
     - 433.92 MHz
   * - Modulation
     - ASK/OOK
     - ASK/OOK
   * - Supply voltage
     - 2.0 to 3.6 V
     - 2.2 to 5 V

- Transmitter: rated output power over 11 dBm; data rate up to 20 kbit/s.
- Receiver: rated sensitivity approximately -108 dBm.

Sensitivity depends on data rate and measurement conditions and does not
guarantee a particular range.

Pinout
~~~~~~

Pin positions and labels differ between boards. Always check the markings on
your modules before wiring. Some boards use ``DAT`` instead of ``DATA``, or
``+`` and ``-`` instead of ``VCC`` and ``GND``.

Transmitter
^^^^^^^^^^^

.. list-table::
   :header-rows: 1

   * - Pin
     - Function
   * - ``VCC``
     - Supply, 2.0 to 3.6 V only
   * - ``GND``
     - Ground
   * - ``DATA``
     - Data input (HIGH means carrier on)
   * - ``ANT``
     - Antenna solder pad
   * - ``EN``
     - Optional enable pin; verify the module-specific function

Do not connect the transmitter to 5 V. If a module has an ``EN`` pin, configure
it only according to that board's documentation.

Receiver
^^^^^^^^

.. list-table::
   :header-rows: 1

   * - Pin
     - Function
   * - ``VCC``
     - Supply, 2.2 to 5 V
   * - ``GND``
     - Ground
   * - ``DATA``
     - Data output (two pins)
   * - ``ANT``
     - Antenna solder pad

The receiver DATA pins are internally connected. Use only one. The data output
voltage can reach the receiver supply voltage.

Connect to the microcontroller
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The transmitting board sends messages and the receiving board receives them,
so two boards are required. The table shows wiring for an Arduino Uno and a
classic ESP32 DevKit.

.. list-table::
   :header-rows: 1

   * - Module
     - Pin
     - Arduino Uno
     - ESP32
   * - Transmitter
     - ``VCC``
     - 3.3 V
     - 3V3
   * - Transmitter
     - ``GND``
     - GND
     - GND
   * - Transmitter
     - ``DATA``
     - Pin 12 (voltage divider)
     - GPIO 7
   * - Receiver
     - ``VCC``
     - 5 V
     - 3V3
   * - Receiver
     - ``GND``
     - GND
     - GND
   * - Receiver
     - ``DATA``
     - Pin 11
     - GPIO 16

.. warning::

   Never power the transmitter from 5 V. The supplier rating is normally
   2.0 to 3.6 V.

.. warning::

   Arduino Uno pins output 5 V. Add a voltage divider before the transmitter
   DATA input: 1 kOhm in series between Pin 12 and DATA, then 2 kOhm from DATA
   to GND. The input voltage is approximately
   ``5 V * 2 kOhm / (1 kOhm + 2 kOhm) = 3.33 V``.

.. warning::

   Classic ESP32 GPIO pins are not 5-V tolerant. Supply the receiver from
   3V3. A 5-V receiver supply can raise the DATA voltage to 5 V and damage
   the ESP32.

All modules must share a common GND connection with their microcontroller.

Wireless data transfer
~~~~~~~~~~~~~~~~~~~~~~

Without an active transmitter, the receiver DATA pin usually shows noise:
random level changes instead of a stable LOW. ASK receivers also need training
pulses at the start of a transfer and a balanced number of 0 and 1 bits
(DC balance) for stable switching. Raw bits are therefore insufficient.
RadioHead provides a protocol that handles this:

.. list-table::
   :header-rows: 1

   * - Task
     - RadioHead solution
   * - Find the receiver start
     - Preamble and start symbol
   * - Balance 0 and 1 bits
     - 4-to-6 bit encoding
   * - Detect transfer errors
     - CRC-16 checksum

Normal UART/Serial output is not suitable directly for this radio link because
it does not provide training pulses or balanced bits. The example has no
acknowledgement and repetitions do not confirm delivery.

Antennas and range
~~~~~~~~~~~~~~~~~~

Without an appropriate antenna, range is greatly reduced and unpredictable.
Connect a wire or spring antenna to each module's ``ANT`` pad.

A simple wire antenna is approximately one quarter of the wavelength. For
433.92 MHz:

.. code-block:: text

   Wavelength         = 300,000 km/s / 433.92 MHz = approximately 69.1 cm
   Quarter wavelength = 69.1 cm / 4                = approximately 17.3 cm

Actual range depends strongly on antenna, mounting, and surroundings. Walls,
metal, and other 433-MHz devices can reduce it considerably.

Examples
--------

You need:

- Two microcontroller boards, one transmitter and one receiver
- A 433-MHz transmitter and receiver set
- Two antennas, each approximately 17.3 cm of wire or a spring antenna
- Jumper wires and a breadboard
- With an Arduino Uno: 1 kOhm and 2 kOhm resistors

Install the library
~~~~~~~~~~~~~~~~~~~

Open the Library Manager in the Arduino IDE, search for **RadioHead** by Mike
McCauley, and install the library. The sketches below are compatible with
RadioHead 1.143.1.

The library is not compatible with rc-switch: a RadioHead receiver cannot
normally decode packets created for `rc-switch
<https://github.com/sui77/rc-switch>`__.

Sender sketch
~~~~~~~~~~~~~

This sketch sends ``Hello`` once per second. The pin constants apply to the
Arduino Uno. For ESP32, use ``RX_PIN = 4``, ``TX_PIN = 18`` and
``PTT_PIN = 10``. PTT is a RadioHead GPIO control pin and remains unconnected
for these modules.

.. code-block:: cpp
   :caption: Sender: sends Hello once per second

   #include <RH_ASK.h>

   constexpr uint16_t BIT_RATE = 2000;
   constexpr uint8_t RX_PIN = 11;
   constexpr uint8_t TX_PIN = 12;
   constexpr uint8_t PTT_PIN = 10;

   RH_ASK driver(BIT_RATE, RX_PIN, TX_PIN, PTT_PIN);

   void setup()
   {
       Serial.begin(9600);
       if (!driver.init()) {
           Serial.println("RadioHead init failed");
           while (true) {
               delay(1000);
           }
       }
   }

   void loop()
   {
       const uint8_t msg[] = "Hello";
       driver.send(msg, sizeof(msg) - 1);
       driver.waitPacketSent();
       delay(1000);
   }

Receiver sketch
~~~~~~~~~~~~~~~

The receiver checks for a packet in every pass of ``loop()`` and prints valid
messages to the Serial Monitor at 9600 baud.

.. code-block:: cpp
   :caption: Receiver: prints received messages

   #include <RH_ASK.h>

   constexpr uint16_t BIT_RATE = 2000;
   constexpr uint8_t RX_PIN = 11;
   constexpr uint8_t TX_PIN = 12;
   constexpr uint8_t PTT_PIN = 10;

   RH_ASK driver(BIT_RATE, RX_PIN, TX_PIN, PTT_PIN);

   void setup()
   {
       Serial.begin(9600);
       if (!driver.init()) {
           Serial.println("RadioHead init failed");
           while (true) {
               delay(1000);
           }
       }
   }

   void loop()
   {
       uint8_t buf[RH_ASK_MAX_MESSAGE_LEN];
       uint8_t len = sizeof(buf);

       if (driver.recv(buf, &len)) {
           Serial.print("Received: ");
           Serial.write(buf, len);
           Serial.println();
       }
   }

Main calls
~~~~~~~~~~

``RH_ASK driver(BIT_RATE, RX_PIN, TX_PIN, PTT_PIN)``
   Sets rate and pins. Sender and receiver must use the same bit rate.

``driver.init()``
   Starts RadioHead and returns ``false`` if initialization fails.

``driver.send(data, len)`` and ``driver.waitPacketSent()``
   Send a message and wait until transmission finishes.

``driver.recv(buf, &len)``
   Is non-blocking and returns ``true`` for a complete message with a valid
   checksum. ``len`` initially contains buffer size and then the received length.

Common pitfalls
---------------

.. warning::

   Powering the transmitter from 5 V or applying a 5-V data signal can damage
   it. Use 3.3 V and, with an Arduino Uno, the voltage divider.

.. warning::

   Supplying the receiver at 5 V on an ESP32 can raise DATA to 5 V and damage
   the ESP32. Use 3.3 V.

.. warning::

   Missing GND connection: every module needs GND connected to its
   microcontroller.

.. tip::

   Raw DATA noise is normal. Use RadioHead with framing and checksum rather
   than reading the pin directly.

.. warning::

   Calling ``recv()`` too infrequently can lose packets. Avoid long ``delay()``
   calls in the receiver loop.

.. warning::

   RadioHead uses Timer 1 by default on the Arduino Uno. It may conflict with
   ``analogWrite()`` on pins 9 and 10 or with the Servo library.

Exercises
---------

#. Replace ``Hello`` with a counter generated by ``snprintf()``. Observe whether
   the receiver misses numbers.
#. Alternate ``ON`` and ``OFF`` and switch an LED at the receiver.
#. Measure range without an antenna, with 17.3 cm wires, and with spring
   antennas.
#. Observe DATA with a logic analyzer and compare idle noise with transmission.

Summary
-------

433-MHz modules provide one-way ASK/OOK data transfer. The transmitter operates
at 2.0 to 3.6 V, while the receiver operates at 2.2 to 5 V. An Arduino Uno
therefore needs a voltage divider on the transmitter data input. RadioHead
handles framing, balanced encoding, and checksum validation. The example
provides neither acknowledgement nor encryption.

See also
--------

- `RadioHead documentation <https://www.airspayce.com/mikem/arduino/RadioHead/>`__
- `rc-switch <https://github.com/sui77/rc-switch>`__
- `RX470-4 receiver <https://qiachip.github.io/qiachip/RX470-4/QIACHIP_RX470-4/>`__
- `WL102-341 transmitter <https://qiachip.github.io/qiachip/WL102-341/QIACHIP_WL102-341/>`__
