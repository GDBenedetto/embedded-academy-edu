Variablen und Datentypen
========================

.. rubric:: Lernziele

- Variablen deklarieren und initialisieren.
- Einen passenden Datentyp anhand seiner Größe auf dem Zielsystem wählen.
- Festbreite-Integer aus ``<stdint.h>`` verwenden.
- ``const``, ``volatile`` und ``static`` richtig einsetzen.

Überblick
----------

Eine Variable ist ein benannter Speicherbereich mit einem *Typ*. Der Typ legt
Speicherbedarf, Wertebereich und erlaubte Operationen fest. Auf
Mikrocontrollern mit wenig RAM ist die Typwahl wichtig.

Grundlagen
----------

Deklaration und Initialisierung
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: c

   int counter;            /* lokale Variable: Wert nicht definiert */
   int speed = 100;        /* Deklaration mit Initialisierung */
   float voltage = 3.3f;   /* f kennzeichnet einen float-Wert */
   char letter = 'A';

Grundlegende Datentypen
~~~~~~~~~~~~~~~~~~~~~~~

Typische Größen grundlegender Typen hängen von Ziel-ABI und Toolchain ab:

.. list-table::
   :header-rows: 1

   * - Typ
     - AVR (Arduino Uno)
     - 32 Bit (ESP32, RP2040)
   * - ``char``
     - 1 Byte
     - 1 Byte
   * - ``int``
     - 2 Byte
     - 4 Byte
   * - ``long``
     - 4 Byte
     - 4 Byte
   * - ``float``
     - 4 Byte
     - 4 Byte
   * - ``double``
     - 4 Byte
     - 8 Byte

``sizeof(typ)`` liefert die Größe in Bytes für das aktuelle Zielsystem.

Festbreite-Integer
~~~~~~~~~~~~~~~~~~

Da ``int`` plattformabhängig ist, verwendet Embedded-Code oft die Typen aus
``<stdint.h>``:

.. list-table::
   :header-rows: 1

   * - Typ
     - Breite
     - Wertebereich
   * - ``uint8_t`` / ``int8_t``
     - 8 Bit
     - 0 bis 255 / -128 bis 127
   * - ``uint16_t`` / ``int16_t``
     - 16 Bit
     - 0 bis 65 535 / -32 768 bis 32 767
   * - ``uint32_t`` / ``int32_t``
     - 32 Bit
     - 0 bis 4 294 967 295 / etwa +/- 2,1 Milliarden

``bool`` (in C aus ``<stdbool.h>``, in C++ eingebaut) speichert ``true`` oder
``false``.

Typqualifizierer
~~~~~~~~~~~~~~~~

``const``
   Der Wert kann nach der Initialisierung über diesen Namen nicht geändert
   werden. Ob er in Flash oder RAM liegt, hängt von Ziel und Toolchain ab.

``volatile``
   Der Wert kann sich außerhalb des normalen Programmablaufs ändern, etwa
   durch Hardware oder einen Interrupt. Der Compiler darf erforderliche
   Lese- und Schreibzugriffe nicht weglassen. Der Zugriff wird dadurch nicht
   atomar.

``static``
   Innerhalb einer Funktion behält die Variable ihren Wert zwischen
   Aufrufen. Auf Dateiebene ist der Name nur in dieser Datei sichtbar.

Geltungsbereich und Lebensdauer
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Lokale** Variablen gelten nur in ihrem Block und liegen meist auf dem
  Stack.
- **Globale** Variablen bestehen während des gesamten Programmlaufs und
  werden mit null initialisiert.

Beispiele
---------

.. code-block:: c

   #include <stdint.h>
   #include <stdbool.h>

   const uint8_t LED_PIN = 13;
   volatile bool buttonPressed = false;   /* wird im Interrupt gesetzt */

   uint16_t read_count(void)
   {
       static uint16_t count = 0;          /* Wert bleibt erhalten */
       return ++count;
   }

Häufige Fehler
---------------

.. warning::

   **Überlauf:** ``uint8_t x = 255; x++;`` ergibt ``0``. Ein Überlauf eines
   vorzeichenbehafteten Integer-Typs ist undefiniertes Verhalten.

.. warning::

   **Ganzzahldivision:** ``5 / 2`` ergibt ``2``. Für ein Ergebnis mit
   Nachkommastellen beispielsweise ``5.0f / 2`` verwenden.

.. warning::

   ``volatile`` macht Mehrbyte-Zugriffe nicht atomar. Auf einem 8-Bit-MCU
   müssen gemeinsam genutzte Werte geschützt werden, wenn ein Interrupt sie
   ändern kann, während der Hauptcode sie liest.

.. tip::

   Manche kleine Mikrocontroller haben keine Gleitkommaeinheit; solche
   Berechnungen können daher langsam sein. Bei knappen Ressourcen
   Festkommaarithmetik erwägen, etwa Millivolt statt Volt.

Übungen
--------

#. ``sizeof`` für die grundlegenden Typen auf dem Board und dem PC ausgeben.
#. Den kleinsten passenden Festbreite-Typ für Prozent, Temperatur in
   Zehntelgrad C von -40 bis 125 Grad C und einen Millisekundenzähler bestimmen.
#. Erklären, warum ein von einem Interrupt verändertes Flag ``volatile``
   sein muss.

Zusammenfassung
---------------

Variablen haben einen Typ, Geltungsbereich und eine Lebensdauer. ``<stdint.h>``
liefert vorhersagbare Größen; ``const`` kennzeichnet feste Werte und
``volatile`` Werte, die durch Hardware oder Interrupts geändert werden.

Siehe auch
----------

- :doc:`operators-and-conditions`
- :doc:`arrays-and-strings`
- :doc:`../03-embedded-systems-fundamentals/memory-and-registers`
