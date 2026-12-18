Operatori e condizioni
======================

.. rubric:: Obiettivi di apprendimento

- Usare operatori aritmetici, di confronto, logici e bit a bit.
- Impostare, cancellare, invertire e verificare singoli bit con maschere.
- Controllare il flusso con ``if``, ``else``, ``switch`` e ``?:``.

Panoramica
----------

Gli operatori combinano valori in espressioni. Le condizioni decidono quale
codice eseguire. Nei sistemi embedded, gli operatori bit a bit sono importanti
perché i registri hardware si controllano bit per bit.

Concetti
--------

Operatori aritmetici e assegnazione
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1

   * - Operatore
     - Significato
     - Esempio
   * - ``+ - * /``
     - Addizione, sottrazione, moltiplicazione, divisione
     - ``avg = sum / n;``
   * - ``%``
     - Resto (solo interi)
     - ``even = (x % 2 == 0);``
   * - ``++ --``
     - Incremento, decremento
     - ``i++;``
   * - ``+= -= *= /=``
     - Assegnazione composta
     - ``total += value;``

Operatori di confronto e logici
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

I confronti (``== != < > <= >=``) restituiscono ``1`` (vero) o ``0`` (falso).
Gli operatori logici combinano le condizioni:

- ``&&`` – AND, ``||`` – OR, ``!`` – NOT.
- La valutazione termina appena il risultato è noto (*short-circuit*).

Operatori bit a bit
~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1

   * - Operatore
     - Significato
   * - ``&``
     - AND
   * - ``|``
     - OR
   * - ``^``
     - XOR
   * - ``~``
     - NOT (inverte tutti i bit)
   * - ``<< >>``
     - Scorrimento a sinistra e a destra

Operazioni comuni sul registro ``reg`` con numero di bit ``n``:

.. code-block:: c

   reg |=  (1u << n);          /* imposta il bit */
   reg &= ~(1u << n);          /* cancella il bit */
   reg ^=  (1u << n);          /* inverte il bit */
   if (reg & (1u << n)) { }    /* verifica il bit */

Condizioni
~~~~~~~~~~

.. code-block:: c

   if (temperature > 30) {
       fan_on();
   } else if (temperature < 25) {
       fan_off();
   } else {
       /* mantiene lo stato corrente */
   }

``switch`` sceglie tra costanti intere:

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

L'operatore condizionale è una forma abbreviata di ``if``/``else``:

.. code-block:: c

   uint8_t level = (adc > 512) ? HIGH : LOW;

Esempi
------

.. code-block:: cpp
   :caption: Un pulsante controlla un LED (Arduino)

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

Errori comuni
-------------

.. warning::

   ``if (x = 5)`` assegna 5 ed è sempre vero. Per confrontare, usare ``==``.

.. warning::

   In ``reg & MASK == 0`` viene valutato prima ``MASK == 0``. Usare le
   parentesi: ``(reg & MASK) == 0``.

.. tip::

   Senza ``break``, un ``switch`` continua nel ``case`` successivo.

Esercizi
--------

#. Impostare i bit 0 e 3 e cancellare il bit 5 di una variabile ``uint8_t``.
#. Usare ``switch`` per stampare il giorno della settimana da un numero 0–6.
#. Modificare l'esempio in modo che ogni pressione del pulsante inverta il LED.

Riepilogo
---------

Gli operatori aritmetici, di confronto e logici formano espressioni; quelli
bit a bit manipolano singoli bit dei registri. ``if``, ``switch`` e ``?:``
controllano il flusso. Le parentesi evitano errori di precedenza.

Vedi anche
----------

- :doc:`variables-and-data-types`
- :doc:`loops`
- :doc:`../03-embedded-systems-fundamentals/memory-and-registers`
