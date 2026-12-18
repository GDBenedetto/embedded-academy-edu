Cicli
=====

.. rubric:: Obiettivi di apprendimento

- Usare i cicli ``for``, ``while`` e ``do``/``while``.
- Controllare i cicli con ``break`` e ``continue``.
- Descrivere il ciclo principale continuo del firmware.
- Sostituire le attese bloccanti con una temporizzazione non bloccante.

Panoramica
----------

I cicli ripetono il codice finché una condizione è vera. Il firmware esegue
spesso un ciclo continuo che legge gli ingressi, elabora i dati e aggiorna le
uscite.

Concetti
--------

Ciclo ``for``
~~~~~~~~~~~~~

Utile quando il numero di iterazioni è noto.

.. code-block:: c

   for (uint8_t i = 0; i < 10; i++) {
       /* viene eseguito 10 volte: i = 0 ... 9 */
   }

Ciclo ``while``
~~~~~~~~~~~~~~~

Verifica la condizione *prima* di ogni iterazione.

.. code-block:: c

   while (!sensor_ready()) {
       /* attende */
   }

Ciclo ``do``/``while``
~~~~~~~~~~~~~~~~~~~~~~

Verifica la condizione *dopo* ogni iterazione; il corpo viene eseguito almeno
una volta.

.. code-block:: c

   do {
       value = read_sensor();
   } while (value == INVALID);

``break`` e ``continue``
~~~~~~~~~~~~~~~~~~~~~~~~

- ``break`` termina subito il ciclo.
- ``continue`` salta il resto dell'iterazione corrente.

Il ciclo principale continuo
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Il firmware bare-metal viene eseguito senza terminare. In C si usa
``for (;;)`` o ``while (1)``; il framework Arduino richiama ripetutamente
``loop()``.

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

Temporizzazione bloccante e non bloccante
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``delay()`` arresta l'intero programma. Durante l'attesa non vengono letti
pulsanti né ricevuti dati. Il codice non bloccante controlla invece il tempo
trascorso:

.. code-block:: cpp

   unsigned long last = 0;

   void loop()
   {
       if (millis() - last >= 500) {
           last += 500;
           digitalWrite(LED_PIN, !digitalRead(LED_PIN));
       }
       /* le altre attività continuano */
   }

La sottrazione ``millis() - last`` gestisce il rollover con l'aritmetica senza
segno, purché l'intervallo misurato sia inferiore all'intero intervallo del
contatore.

Esempi
------

.. code-block:: cpp
   :caption: Media di 16 letture analogiche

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

Errori comuni
-------------

.. warning::

   ``for (uint8_t i = 0; i < 300; i++)`` non termina: ``uint8_t`` arriva
   al massimo a 255. Scegliere un contatore che possa contenere il limite.

.. warning::

   Un ciclo ``while`` senza timeout può bloccare il dispositivo se l'hardware
   non risponde. Aggiungere un timeout o un watchdog.

.. tip::

   Un array di ``N`` elementi usa gli indici da ``0`` a ``N - 1``. Usare
   ``i < N`` e non ``i <= N``.

Esercizi
--------

#. Stampare i numeri da 1 a 20 e saltare i multipli di 3 con ``continue``.
#. Far lampeggiare due LED a intervalli di 300 ms e 700 ms senza ``delay()``.
#. Attendere la pressione di un pulsante con un timeout di 5 secondi.

Riepilogo
---------

``for``, ``while`` e ``do``/``while`` ripetono il codice; ``break`` e
``continue`` modificano il flusso. Il firmware usa un ciclo continuo e
``millis()`` consente temporizzazioni non bloccanti.

Vedi anche
----------

- :doc:`operators-and-conditions`
- :doc:`functions`
- :doc:`../04-microcontroller-programming/timers-and-counters`
