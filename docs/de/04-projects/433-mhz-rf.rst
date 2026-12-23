.. _projects-433-mhz-rf:

433-MHz-Funkprojekt
===================

.. code-block:: text

   src/
   ├── sender/
   │   └── sender.ino
   └── receiver/
       └── receiver.ino

Überblick
---------

Dieses Projekt ersetzt die kabelgebundene Verbindung aus dem
:doc:`UART-Projekt <uart>` durch eine unidirektionale 433-MHz-Funkverbindung.
Der Sender liest drei Taster und zwei Potentiometer und überträgt die Werte
gemeinsam als CSV-Funkpaket, zum Beispiel ``1,0,1,512,768``. Der Empfänger gibt
die Werte jedes gültigen Pakets im Seriellen Monitor aus.

Die Sketche verwenden zwei ESP32-S3-DevKitC-1-Boards und ASK/OOK-Module mit der
Bibliothek RadioHead ``RH_ASK`` bei 2 kbit/s. Der Sender tastet die Eingänge
alle 50 ms ab und sendet nur bei Änderungen, höchstens jedoch einmal alle
2 Sekunden. Die Potentiometerwerte bleiben mit 10-Bit-Auflösung im Bereich
0 bis 1023.

Anschlüsse
----------

Die Pinbeschriftung der Funkmodule kann variieren. Prüfe den Aufdruck deiner
konkreten Platine, bevor du sie anschließt.

.. list-table::
   :header-rows: 1

   * - Bauteil
     - Anschlüsse
   * - Taster 1 bis 3 (Sender-Board)
     - Jeweils GPIO4, GPIO5 oder GPIO6 mit einem Taster nach GND verbinden.
   * - Potentiometer 1 (Sender-Board)
     - Mittelanschluss an GPIO1; äußere Anschlüsse an 3V3 und GND.
   * - Potentiometer 2 (Sender-Board)
     - Mittelanschluss an GPIO2; äußere Anschlüsse an 3V3 und GND.
   * - 433-MHz-Sendermodul
     - ``VCC`` an 3V3, ``GND`` an GND des Sender-Boards, ``DATA`` an GPIO18.
   * - 433-MHz-Empfängermodul
     - ``VCC`` an 3V3, ``GND`` an GND des Empfänger-Boards, einen ``DATA``-Pin an GPIO17.
   * - Antennen
     - Je Modul ein etwa 17,3 cm langer Draht am ``ANT``-Anschluss.

.. warning::

   Versorge beide Funkmodule und die Potentiometer mit 3,3 V. Verbinde die
   Module nicht mit 5 V: Der Sender verträgt laut Anbieter höchstens 3,6 V.
   Werden Empfänger und ESP32-S3 mit 3,3 V betrieben, bleibt auch der
   DATA-Pegel im sicheren Logikbereich des Boards. Verbinde GPIOs nicht mit
   5-V-Signalen.

Die Stiftleisten der beiden Boards müssen nicht miteinander verbunden werden:
die Datenübertragung erfolgt per Funk. RadioHead verwendet GPIO7 als
PTT-Steuerpin, der bei diesem Modul unbeschaltet bleibt. Der ungenutzte
Empfangspin des Sender-Sketches und der ungenutzte Sendepin des
Empfänger-Sketches bleiben ebenfalls frei.

Bibliothek installieren
-----------------------

Installiere im Arduino IDE Library Manager **RadioHead** von Mike McCauley,
Version 1.143.1. Die Bibliothek kümmert sich um den Nachrichtenanfang und die
Prüfsumme. Sender und Empfänger müssen dieselbe Bitrate verwenden.

Sketche
-------

Der Sender behält die Funktionen ``readValue()`` und ``sendValue()`` aus dem
UART-Projekt bei. ``sendValue()`` formt dieselbe CSV-Zeile und übergibt sie
statt an ``Serial`` an RadioHead. Der Empfänger behält die eigene Funktion
``readString()`` samt CSV-Aufteilung; sie verarbeitet nun den von RadioHead
empfangenen Datenpuffer anstelle einer seriellen Zeile.

``src/sender/sender.ino``
~~~~~~~~~~~~~~~~~~~~~~~~~

.. literalinclude:: ../../../projects/433-mhz-rf/src/sender/sender.ino
   :language: cpp

``src/receiver/receiver.ino``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. literalinclude:: ../../../projects/433-mhz-rf/src/receiver/receiver.ino
   :language: cpp

Grenzen
-------

Die Verbindung ist unidirektional und hat keine Empfangsbestätigung. Ein
verlorenes Paket wird nicht erneut gesendet; der Empfänger zeigt daher bis zum
nächsten gültigen Paket den zuletzt empfangenen Wert an. Die Reichweite hängt
stark von Antenne und Umgebung ab. Beachte außerdem die örtlichen Vorgaben zu
Frequenz, Sendeleistung und Sendedauer.

Siehe auch
----------

- :doc:`uart`
