Fondamenti di C
===============

.. rubric:: Obiettivi di apprendimento

- Spiegare perché C è importante nei sistemi embedded.
- Descrivere la struttura di un file sorgente e di un programma C.
- Illustrare il passaggio dal codice sorgente al firmware.
- Scrivere, compilare ed eseguire un primo programma C.

Panoramica
----------

C è un linguaggio compilato, tipizzato staticamente e procedurale. Consente
l'accesso diretto alla memoria e all'hardware ed è portabile tra processori.
Per questo è molto usato nel firmware dei microcontrollori, nei kernel e nei
driver.

Molti SDK dei produttori, come ESP-IDF e Raspberry Pi Pico SDK, sono scritti
in C. Anche gli sketch Arduino vengono compilati con un compilatore C/C++.

Concetti
--------

Struttura di un programma C
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Un programma C è composto da uno o più file sorgente (``.c``) e file header
(``.h``). Nei programmi Hosted, l'esecuzione inizia dalla funzione ``main``.

.. code-block:: c
   :caption: hello.c

   #include <stdio.h>          /* include un header */

   int main(void)              /* punto di ingresso */
   {
       printf("Ciao, mondo embedded!\n");
       return 0;               /* 0 indica il successo */
   }

- ``#include`` include un header prima della compilazione.
- Le istruzioni terminano con il punto e virgola ``;``.
- I blocchi sono racchiusi tra parentesi graffe ``{ }``.
- I commenti usano ``/* ... */`` oppure ``// ...``.

File sorgente e header
~~~~~~~~~~~~~~~~~~~~~~

Gli header contengono le *dichiarazioni*; i file sorgente contengono le
*definizioni*. Le include guard impediscono di includere più volte lo stesso
header.

.. code-block:: c
   :caption: led.h

   #ifndef LED_H
   #define LED_H

   void led_init(void);
   void led_toggle(void);

   #endif /* LED_H */

Dal sorgente al firmware
~~~~~~~~~~~~~~~~~~~~~~~~

#. **Preprocessore** – elabora ``#include``, ``#define`` e ``#if``.
#. **Compilatore** – traduce ogni file ``.c`` in un file oggetto (``.o``).
#. **Linker** – unisce file oggetto e librerie in un eseguibile (``.elf``) e
   assegna codice e dati agli indirizzi di memoria del dispositivo.
#. **Conversione e caricamento** – il file ``.elf`` viene spesso convertito
   in ``.bin`` o ``.hex`` e caricato sul microcontrollore.

Su un PC il codice viene compilato per il computer host; per un microcontrollore
si usa un *cross-compiler*, come ``arm-none-eabi-gcc`` o ``avr-gcc``.

Ambienti Hosted e Freestanding
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Un programma per PC funziona con un sistema operativo (*Hosted*). Il firmware
spesso funziona senza sistema operativo (*Freestanding*): ``main`` non
termina e funzioni come ``printf`` possono mancare o inviare dati tramite
seriale.

Esempi
------

Compilare ed eseguire il primo programma su PC:

.. code-block:: console

   $ gcc -Wall -Wextra -std=c11 hello.c -o hello
   $ ./hello
   Ciao, mondo embedded!

Un programma bare-metal tipico resta in ``main``:

.. code-block:: c

   #include "led.h"

   int main(void)
   {
       led_init();
       for (;;) {
           led_toggle();
           delay_ms(500);     /* delay_ms è fornita dall'SDK del dispositivo */
       }
   }

Errori comuni
-------------

.. warning::

   C non controlla i limiti degli array e non inizializza automaticamente le
   variabili locali. Accedere a una variabile non inizializzata o oltre la
   fine di un array causa comportamento indefinito.

.. tip::

   Durante l'apprendimento, compilare con gli avvisi attivi (``-Wall -Wextra``)
   e trattarli come errori.

Esercizi
--------

#. Compilare ``hello.c`` e modificare il messaggio.
#. Separare il programma in ``main.c``, ``greeting.c`` e ``greeting.h`` e
   compilare insieme tutti i file.
#. Eseguire solo il preprocessore (``gcc -E hello.c``) e osservare il risultato.

Riepilogo
---------

I programmi C sono composti da file sorgente e header e vengono trasformati
in firmware dal preprocessore, dal compilatore e dal linker. Poiché C è
vicino all'hardware, la sicurezza della memoria dipende dal programmatore.

Vedi anche
----------

- :doc:`cpp-fundamentals`
- :doc:`variables-and-data-types`
- :doc:`../01-development-tools-and-workflow/build-systems`
