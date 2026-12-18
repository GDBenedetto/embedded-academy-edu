Operatoren und Bedingungen
==========================

.. rubric:: Lernziele

- Arithmetische, Vergleichs-, logische und bitweise Operatoren verwenden.
- Einzelne Bits mit Masken setzen, löschen, umschalten und prüfen.
- Den Programmablauf mit ``if``, ``else``, ``switch`` und ``?:`` steuern.

Überblick
----------

Operatoren verknüpfen Werte zu Ausdrücken. Bedingungen entscheiden, welcher
Code ausgeführt wird. In eingebetteten Systemen sind bitweise Operatoren
besonders wichtig, weil Hardware-Register bitweise gesteuert werden.

Grundlagen
----------

Arithmetische Operatoren und Zuweisungen
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1

   * - Operator
     - Bedeutung
     - Beispiel
   * - ``+ - * /``
     - Addieren, Subtrahieren, Multiplizieren, Dividieren
     - ``avg = sum / n;``
   * - ``%``
     - Rest (nur Integer)
     - ``even = (x % 2 == 0);``
   * - ``++ --``
     - Erhöhen, Verringern
     - ``i++;``
   * - ``+= -= *= /=``
     - Zusammengesetzte Zuweisung
     - ``total += value;``

Vergleichs- und logische Operatoren
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Vergleiche (``== != < > <= >=``) liefern ``1`` (wahr) oder ``0`` (falsch).
Logische Operatoren verknüpfen Bedingungen:

- ``&&`` – UND, ``||`` – ODER, ``!`` – NICHT.
- Die Auswertung endet, sobald das Ergebnis feststeht (*Kurzschlussauswertung*).

Bitweise Operatoren
~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1

   * - Operator
     - Bedeutung
   * - ``&``
     - UND
   * - ``|``
     - ODER
   * - ``^``
     - XOR
   * - ``~``
     - NICHT (alle Bits invertieren)
   * - ``<< >>``
     - Links- und Rechtsschieben

Typische Operationen am Register ``reg`` mit Bitnummer ``n``:

.. code-block:: c

   reg |=  (1u << n);          /* Bit setzen */
   reg &= ~(1u << n);          /* Bit löschen */
   reg ^=  (1u << n);          /* Bit umschalten */
   if (reg & (1u << n)) { }    /* Bit prüfen */

Bedingungen
~~~~~~~~~~~

.. code-block:: c

   if (temperature > 30) {
       fan_on();
   } else if (temperature < 25) {
       fan_off();
   } else {
       /* aktuellen Zustand beibehalten */
   }

``switch`` wählt zwischen ganzzahligen Konstanten:

.. code-block:: c

   switch (mode) {
   case MODE_IDLE:
       led_off();
       break;
   case MODE_RUN:
       led_on();
       break;
   default:
       error();
       break;
   }

Der bedingte Operator ist eine Kurzform von ``if``/``else``:

.. code-block:: c

   uint8_t level = (adc > 512) ? HIGH : LOW;

Beispiele
---------

.. code-block:: cpp
   :caption: Eine Taste steuert eine LED (Arduino)

   constexpr int BUTTON_PIN = 2;
   constexpr int LED_PIN = 13;

   void setup()
   {
       pinMode(BUTTON_PIN, INPUT_PULLUP);
       pinMode(LED_PIN, OUTPUT);
   }

   void loop()
   {
       bool pressed = (digitalRead(BUTTON_PIN) == LOW);
       digitalWrite(LED_PIN, pressed ? HIGH : LOW);
   }

Häufige Fehler
---------------

.. warning::

   ``if (x = 5)`` weist 5 zu und ist daher immer wahr. Zum Vergleichen
   ``==`` verwenden.

.. warning::

   Bei ``reg & MASK == 0`` wird zuerst ``MASK == 0`` ausgewertet. Klammern
   verwenden: ``(reg & MASK) == 0``.

.. tip::

   Ohne ``break`` läuft ein ``switch`` in den nächsten ``case`` weiter.

Übungen
--------

#. Bits 0 und 3 einer ``uint8_t``-Variablen setzen und Bit 5 löschen.
#. Mit ``switch`` den Wochentag für eine Zahl von 0 bis 6 ausgeben.
#. Das Beispiel so ändern, dass jede Tastenbetätigung die LED umschaltet.

Zusammenfassung
---------------

Arithmetische, Vergleichs- und logische Operatoren bilden Ausdrücke;
bitweise Operatoren bearbeiten einzelne Registerbits. ``if``, ``switch`` und
``?:`` steuern den Ablauf. Klammern vermeiden Fehler durch Operatorrangfolge.

Siehe auch
----------

- :doc:`variables-and-data-types`
- :doc:`loops`
- :doc:`../03-embedded-systems-fundamentals/memory-and-registers`
