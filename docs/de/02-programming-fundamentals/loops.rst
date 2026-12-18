Schleifen
=========

.. rubric:: Lernziele

- ``for``, ``while`` und ``do``/``while`` verwenden.
- Schleifen mit ``break`` und ``continue`` steuern.
- Die Superloop-Struktur von Firmware erklären.
- Blockierende Verzögerungen durch nicht blockierende Zeitmessung ersetzen.

Überblick
----------

Schleifen wiederholen Code, solange eine Bedingung wahr ist. Firmware läuft
meist in einer Endlosschleife, die Eingaben liest, Daten verarbeitet und
Ausgänge aktualisiert.

Grundlagen
----------

``for``-Schleife
~~~~~~~~~~~~~~~~

Geeignet, wenn die Anzahl der Wiederholungen bekannt ist.

.. code-block:: c

   for (uint8_t i = 0; i < 10; i++) {
       /* läuft 10-mal: i = 0 ... 9 */
   }

``while``-Schleife
~~~~~~~~~~~~~~~~~~

Prüft die Bedingung *vor* jedem Durchlauf.

.. code-block:: c

   while (!sensor_ready()) {
       /* warten */
   }

``do``/``while``-Schleife
~~~~~~~~~~~~~~~~~~~~~~~~~

Prüft die Bedingung *nach* jedem Durchlauf; der Schleifenkörper läuft
mindestens einmal.

.. code-block:: c

   do {
       value = read_sensor();
   } while (value == INVALID);

``break`` und ``continue``
~~~~~~~~~~~~~~~~~~~~~~~~~~

- ``break`` beendet die Schleife sofort.
- ``continue`` überspringt den Rest des aktuellen Durchlaufs.

Die Superloop
~~~~~~~~~~~~~

Bare-Metal-Firmware läuft dauerhaft. In C verwendet man ``for (;;)`` oder
``while (1)``; das Arduino-Framework ruft ``loop()`` wiederholt auf.

.. code-block:: c

   int main(void)
   {
       init_hardware();
       for (;;) {
           read_inputs();
           process();
           write_outputs();
       }
   }

Blockierende und nicht blockierende Zeitmessung
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``delay()`` hält das gesamte Programm an. Währenddessen werden weder Tasten
gelesen noch Daten empfangen. Nicht blockierender Code prüft stattdessen die
vergangene Zeit:

.. code-block:: cpp

   unsigned long last = 0;

   void loop()
   {
       if (millis() - last >= 500) {
           last += 500;
           digitalWrite(LED_PIN, !digitalRead(LED_PIN));
       }
       /* andere Aufgaben laufen weiter */
   }

Die Subtraktion ``millis() - last`` berücksichtigt den Überlauf durch
vorzeichenlose Arithmetik, sofern das gemessene Intervall kürzer als der
gesamte Wertebereich des Zeitgebers ist.

Beispiele
---------

.. code-block:: cpp
   :caption: Mittelwert aus 16 Analogmessungen

   constexpr int SENSOR_PIN = A0;
   constexpr uint8_t SAMPLES = 16;

   uint16_t read_average()
   {
       uint32_t sum = 0;
       for (uint8_t i = 0; i < SAMPLES; i++) {
           sum += analogRead(SENSOR_PIN);
       }
       return sum / SAMPLES;
   }

Häufige Fehler
---------------

.. warning::

   ``for (uint8_t i = 0; i < 300; i++)`` endet nie: ``uint8_t`` kann nur bis
   255 zählen. Der Schleifenzähler muss den Grenzwert darstellen können.

.. warning::

   Eine ``while``-Schleife ohne Zeitlimit kann das Gerät bei einem
   Hardwarefehler blockieren. Ein Zeitlimit oder Watchdog hilft.

.. tip::

   Ein Array mit ``N`` Elementen hat die Indizes ``0`` bis ``N - 1``. Daher
   ``i < N`` statt ``i <= N`` verwenden.

Übungen
--------

#. Die Zahlen 1 bis 20 ausgeben und Vielfache von 3 mit ``continue``
   überspringen.
#. Zwei LEDs ohne ``delay()`` unabhängig mit 300 ms und 700 ms blinken lassen.
#. Mit einem Zeitlimit von 5 Sekunden auf einen Tastendruck warten.

Zusammenfassung
---------------

``for``, ``while`` und ``do``/``while`` wiederholen Code; ``break`` und
``continue`` steuern den Ablauf. Firmware läuft in einer Superloop.
Nicht blockierende Zeitmessung mit ``millis()`` hält sie reaktionsfähig.

Siehe auch
----------

- :doc:`operators-and-conditions`
- :doc:`functions`
- :doc:`../04-microcontroller-programming/timers-and-counters`
