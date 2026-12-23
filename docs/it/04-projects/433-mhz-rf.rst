.. _projects-433-mhz-rf:

Progetto RF a 433 MHz
=====================

.. code-block:: text

   src/
   ├── sender/
   │   └── sender.ino
   └── receiver/
       └── receiver.ino

Panoramica
----------

Questo progetto sostituisce il collegamento cablato del
:doc:`progetto UART <uart>` con un collegamento radio unidirezionale a 433 MHz.
Il trasmettitore legge tre pulsanti e due potenziometri, poi invia insieme i
valori in un pacchetto CSV, ad esempio ``1,0,1,512,768``. Il ricevitore stampa
i valori di ogni pacchetto valido nel Monitor Seriale.

Gli sketch usano due schede ESP32-S3-DevKitC-1 e moduli ASK/OOK con la libreria
RadioHead ``RH_ASK`` a 2 kbit/s. Il trasmettitore campiona gli ingressi ogni
50 ms e invia solo quando i valori cambiano, con un intervallo minimo di
2 secondi tra i pacchetti. Le letture dei potenziometri mantengono la
risoluzione a 10 bit del progetto UART, da 0 a 1023.

Collegamenti
------------

Le etichette dei pin possono variare tra i moduli radio. Controlla le
indicazioni sulle schede specifiche prima di collegarle.

.. list-table::
   :header-rows: 1

   * - Componente
     - Collegamenti
   * - Pulsanti 1-3 (scheda trasmittente)
     - Collega GPIO4, GPIO5 o GPIO6 a GND tramite ciascun pulsante.
   * - Potenziometro 1 (scheda trasmittente)
     - Cursore su GPIO1; terminali esterni a 3V3 e GND.
   * - Potenziometro 2 (scheda trasmittente)
     - Cursore su GPIO2; terminali esterni a 3V3 e GND.
   * - Modulo trasmettitore a 433 MHz
     - ``VCC`` a 3V3, ``GND`` alla GND della scheda trasmittente, ``DATA`` a GPIO18.
   * - Modulo ricevitore a 433 MHz
     - ``VCC`` a 3V3, ``GND`` alla GND della scheda ricevente, un pin ``DATA`` a GPIO17.
   * - Antenne
     - Collega un filo di circa 17,3 cm al contatto ``ANT`` di ciascun modulo.

.. warning::

   Alimenta entrambi i moduli radio e i potenziometri a 3,3 V. Non alimentarli
   a 5 V: il trasmettitore è specificato per un massimo di 3,6 V. Alimentando
   il ricevitore e l'ESP32-S3 a 3,3 V, anche l'uscita DATA rimane nel campo
   logico della scheda. Non collegare segnali a 5 V ai pin GPIO.

Le due schede non richiedono un collegamento cablato tra loro: i dati passano
via radio. RadioHead usa GPIO7 come pin di controllo PTT, che resta scollegato
con questi moduli. Anche il pin di ricezione inutilizzato dello sketch del
trasmettitore e il pin di trasmissione inutilizzato dello sketch del ricevitore
restano scollegati.

Installare la libreria
----------------------

Installa **RadioHead** di Mike McCauley, versione 1.143.1, dal Library Manager
dell'IDE Arduino. La libreria gestisce l'inquadramento dei pacchetti e i
checksum. Trasmettitore e ricevitore devono usare la stessa velocità in bit.

Sketch
------

Il trasmettitore mantiene le funzioni ``readValue()`` e ``sendValue()`` del
progetto UART. ``sendValue()`` crea la stessa riga CSV e la passa a RadioHead
anziché a ``Serial``. Il ricevitore mantiene la propria funzione
``readString()`` e il parsing CSV; ora elabora il buffer ricevuto da RadioHead
invece di una riga seriale.

``src/sender/sender.ino``
~~~~~~~~~~~~~~~~~~~~~~~~~

.. literalinclude:: ../../../projects/433-mhz-rf/src/sender/sender.ino
   :language: cpp

``src/receiver/receiver.ino``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. literalinclude:: ../../../projects/433-mhz-rf/src/receiver/receiver.ino
   :language: cpp

Limiti
------

Il collegamento è unidirezionale e non prevede conferma di ricezione. Un
pacchetto perso non viene ritrasmesso, quindi il ricevitore continua a mostrare
gli ultimi valori validi fino al pacchetto successivo. La portata dipende molto
dall'antenna e dall'ambiente. Verifica le norme locali su frequenza, potenza di
trasmissione e tempo di trasmissione.

Vedi anche
----------

- :doc:`uart`
