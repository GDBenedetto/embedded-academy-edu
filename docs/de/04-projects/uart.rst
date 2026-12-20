.. _projects-uart:

UART
====

Der Sender liest drei Taster (Pins 2, 3 und 4) und zwei Potentiometer
(``A0`` und ``A1``). Er sendet die fünf Werte in dieser Reihenfolge als
CSV-Zeile mit 9600 Baud, z. B. ``1,0,1,512,768``. Der Empfänger gibt die
Werte einmal pro gültiger Zeile aus.

Verbinde den TX-Pin des Senders mit dem RX-Pin des Empfängers. Die Boards
brauchen eine gemeinsame Masse (GND) und kompatible Logikpegel.

.. image:: images/lab5-4.png
   :alt: Schaltplan für die UART-Kommunikation zwischen zwei Arduinos
   :width: 100%

.. code-block:: text

   src/
   ├── sender/
   │   └── sender.ino
   └── receiver/
       └── receiver.ino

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
