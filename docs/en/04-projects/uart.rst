.. _projects-uart:

UART
====

.. code-block:: text

   src/
   ├── sender/
   │   └── sender.ino
   └── receiver/
       └── receiver.ino

The sender reads three pushbuttons (pins 2, 3, and 4) and two potentiometers
(``A0`` and ``A1``). It sends the five values in that order as a CSV line at
9600 baud, for example ``1,0,1,512,768``. The receiver prints the values
once per valid line.

Connect the sender's TX pin to the receiver's RX pin. The boards need a
common ground (GND) and compatible logic levels.

``src/sender/sender.ino``
-------------------------

.. container:: uart-source

   .. literalinclude:: ../../../projects/uart/src/sender/sender.ino
      :language: cpp

``src/receiver/receiver.ino``
-----------------------------

.. container:: uart-source

   .. literalinclude:: ../../../projects/uart/src/receiver/receiver.ino
      :language: cpp
