Variabili e tipi di dati
========================

.. rubric:: Obiettivi di apprendimento

- Dichiarare e inizializzare le variabili.
- Scegliere un tipo di dato considerando la dimensione sul microcontrollore.
- Usare gli interi a larghezza fissa di ``<stdint.h>``.
- Applicare correttamente ``const``, ``volatile`` e ``static``.

Panoramica
----------

Una variabile è una posizione di memoria con un nome e un *tipo*. Il tipo
determina la dimensione, i valori rappresentabili e le operazioni consentite.
Nei microcontrollori con poca RAM la scelta del tipo è importante.

Concetti
--------

Dichiarazione e inizializzazione
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: c

   int counter;            /* variabile locale: valore non definito */
   int speed = 100;        /* dichiarazione con inizializzazione */
   float voltage = 3.3f;   /* f indica un valore float */
   char letter = 'A';

Tipi di dato fondamentali
~~~~~~~~~~~~~~~~~~~~~~~~~

Le dimensioni tipiche dei tipi fondamentali dipendono dall'ABI e dalla toolchain:

.. list-table::
   :header-rows: 1

   * - Tipo
     - AVR (Arduino Uno)
     - 32 bit (ESP32, RP2040)
   * - ``char``
     - 1 byte
     - 1 byte
   * - ``int``
     - 2 byte
     - 4 byte
   * - ``long``
     - 4 byte
     - 4 byte
   * - ``float``
     - 4 byte
     - 4 byte
   * - ``double``
     - 4 byte
     - 8 byte

``sizeof(tipo)`` restituisce la dimensione in byte per il sistema corrente.

Interi a larghezza fissa
~~~~~~~~~~~~~~~~~~~~~~~~

Poiché ``int`` cambia tra le piattaforme, il codice embedded usa spesso i tipi
di ``<stdint.h>``:

.. list-table::
   :header-rows: 1

   * - Tipo
     - Larghezza
     - Intervallo
   * - ``uint8_t`` / ``int8_t``
     - 8 bit
     - 0 a 255 / -128 a 127
   * - ``uint16_t`` / ``int16_t``
     - 16 bit
     - 0 a 65 535 / -32 768 a 32 767
   * - ``uint32_t`` / ``int32_t``
     - 32 bit
     - 0 a 4 294 967 295 / circa +/- 2,1 miliardi

In C, ``bool`` richiede ``<stdbool.h>``; in C++ è integrato. Memorizza
``true`` o ``false``.

Qualificatori
~~~~~~~~~~~~~

``const``
   Il valore non può essere modificato tramite questo nome dopo
   l'inizializzazione. La posizione in flash o RAM dipende dal dispositivo e
   dalla toolchain.

``volatile``
   Il valore può cambiare fuori dal normale flusso del programma, ad esempio
   per effetto dell'hardware o di un interrupt. Il compilatore non può
   omettere le letture e scritture necessarie. Non rende atomico l'accesso.

``static``
   Dentro una funzione, la variabile mantiene il valore tra le chiamate. A
   livello di file, il nome è visibile solo in quel file.

Ambito e durata
~~~~~~~~~~~~~~~

- Le variabili **locali** esistono solo nel blocco e di solito risiedono nello
  stack.
- Le variabili **globali** esistono per tutta l'esecuzione e sono inizializzate
  a zero.

Esempi
------

.. code-block:: c

   #include <stdint.h>
   #include <stdbool.h>

   const uint8_t LED_PIN = 13;
   volatile bool buttonPressed = false;   /* impostato in un interrupt */

   uint16_t read_count(void)
   {
       static uint16_t count = 0;          /* conserva il valore */
       return ++count;
   }

Errori comuni
-------------

.. warning::

   **Overflow:** ``uint8_t x = 255; x++;`` produce ``0``. L'overflow di un
   intero con segno causa comportamento indefinito.

.. warning::

   **Divisione tra interi:** ``5 / 2`` produce ``2``. Per un risultato
   decimale, usare ad esempio ``5.0f / 2``.

.. warning::

   ``volatile`` non rende atomici gli accessi a più byte. Su un microcontrollore
   a 8 bit, proteggere i valori condivisi che un interrupt può modificare
   mentre il programma principale li legge.

.. tip::

   Alcuni microcontrollori piccoli non hanno un'unità in virgola mobile, quindi
   queste operazioni possono essere lente. Se memoria o prestazioni sono
   limitate, valutare l'aritmetica intera, ad esempio millivolt invece di volt.

Esercizi
--------

#. Stampare ``sizeof`` per i tipi fondamentali sulla scheda e sul PC.
#. Scegliere il tipo a larghezza fissa più piccolo per una percentuale, una
   temperatura in decimi di grado C da -40 a 125 gradi C e un contatore in
   millisecondi.
#. Spiegare perché un flag modificato da un interrupt deve essere ``volatile``.

Riepilogo
---------

Le variabili hanno un tipo, un ambito e una durata. ``<stdint.h>`` offre
dimensioni prevedibili; ``const`` indica valori fissi e ``volatile`` valori
modificati dall'hardware o dagli interrupt.

Vedi anche
----------

- :doc:`operators-and-conditions`
- :doc:`arrays-and-strings`
- :doc:`../03-embedded-systems-fundamentals/memory-and-registers`
