.. _projects-433-mhz-rf:

433-MHz RF Project
==================

.. code-block:: text

   src/
   ├── sender/
   │   └── sender.ino
   └── receiver/
       └── receiver.ino

Overview
--------

This project replaces the wired connection in the :doc:`UART project <uart>`
with a one-way 433-MHz radio link. The sender reads three pushbuttons and two
potentiometers, then transmits their values together as a CSV packet, for
example ``1,0,1,512,768``. The receiver prints the values of each valid packet
to the Serial Monitor.

The sketches use two ESP32-S3-DevKitC-1 boards and ASK/OOK modules with the
RadioHead ``RH_ASK`` library at 2 kbit/s. The sender samples the inputs every
50 ms and transmits only when values change, with a minimum interval of
2 seconds between packets. The potentiometer readings retain the UART
project's 10-bit range of 0 to 1023.

Connections
-----------

Pin labels can vary between radio modules. Check the markings on your specific
boards before wiring them.

.. list-table::
   :header-rows: 1

   * - Component
     - Connections
   * - Pushbuttons 1 to 3 (sender board)
     - Connect GPIO4, GPIO5, or GPIO6 to GND through each button.
   * - Potentiometer 1 (sender board)
     - Wiper to GPIO1; outer terminals to 3V3 and GND.
   * - Potentiometer 2 (sender board)
     - Wiper to GPIO2; outer terminals to 3V3 and GND.
   * - 433-MHz transmitter
     - ``VCC`` to 3V3, ``GND`` to the sender board's GND, ``DATA`` to GPIO18.
   * - 433-MHz receiver
     - ``VCC`` to 3V3, ``GND`` to the receiver board's GND, one ``DATA`` pin to GPIO17.
   * - Antennas
     - Add an approximately 17.3 cm wire to the ``ANT`` connection on each module.

.. warning::

   Power both radio modules and the potentiometers from 3.3 V. Do not power
   them from 5 V: the transmitter is rated for a maximum of 3.6 V. Powering the
   receiver and ESP32-S3 at 3.3 V also keeps its DATA output within the board's
   logic range. Do not connect 5 V signals to GPIO pins.

The two boards do not need a wired connection to each other; data travels over
the radio link. RadioHead uses GPIO7 as its PTT control pin, which remains
unconnected for these modules. The sender sketch's unused receive pin and the
receiver sketch's unused transmit pin also remain unconnected.

Installing the library
----------------------

Install **RadioHead** by Mike McCauley, version 1.143.1, from the Arduino IDE
Library Manager. The library handles packet framing and checksums. The sender
and receiver must use the same bit rate.

Sketches
--------

The sender retains the UART project's ``readValue()`` and ``sendValue()``
functions. ``sendValue()`` formats the same CSV line, then passes it to
RadioHead instead of ``Serial``. The receiver retains its own ``readString()``
function and CSV parsing; it now processes the data buffer received by
RadioHead instead of a serial line.

``src/sender/sender.ino``
~~~~~~~~~~~~~~~~~~~~~~~~~

.. literalinclude:: ../../../projects/433-mhz-rf/src/sender/sender.ino
   :language: cpp

``src/receiver/receiver.ino``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. literalinclude:: ../../../projects/433-mhz-rf/src/receiver/receiver.ino
   :language: cpp

Limitations
-----------

The link is one-way and has no delivery acknowledgement. A lost packet is not
retried, so the receiver keeps displaying the last valid values until another
packet arrives. Range depends strongly on the antenna and surroundings. Check
local rules for frequency, transmit power, and airtime.

See also
--------

- :doc:`uart`
