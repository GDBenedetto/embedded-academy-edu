.. _wc-433-mhz-rf-transmitter-and-receiver:

Trasmettitore e ricevitore RF a 433 MHz
=======================================

.. rubric:: Obiettivi di apprendimento

- Spiegare la modulazione ASK/OOK dei moduli a 433 MHz.
- Associare i pin del trasmettitore e del ricevitore.
- Collegare entrambi i moduli in sicurezza ad Arduino Uno o ESP32.
- Usare RadioHead per inviare e ricevere messaggi di testo.

Panoramica
----------

Un gruppo a 433 MHz trasferisce dati via radio da un microcontrollore a un
altro. È formato da un **trasmettitore** e da un **ricevitore**, normalmente
operanti a 433,92 MHz. I moduli richiedono poche connessioni. Gli impieghi
tipici includono telecomandi, sensori meteo e contatti porta.

I moduli presentano limiti importanti:

- Il collegamento descritto qui non fornisce conferme di ricezione (ACK).
- I moduli non offrono crittografia: un ricevitore adeguato in portata può
  intercettare o registrare la trasmissione.
- Non sono adatti a impieghi critici per la sicurezza, come serrature o allarmi.
- La portata dipende molto dall'antenna e dall'ambiente.

.. note::

   In Europa la banda da 433,05 a 434,79 MHz è una banda ISM. Potenza emessa e
   tempo di trasmissione sono soggetti a norme locali. Controlla le regole del
   tuo paese prima di usare i moduli.

Concetti
--------

Modulazione ASK/OOK
~~~~~~~~~~~~~~~~~~~

I moduli trasmettono dati usando **ASK** (*Amplitude Shift Keying*). Il
trasmettitore alterna l'ampiezza di una portante radio tra due stati. La forma
più semplice è **OOK** (*On-Off Keying*): per un 1 trasmette la portante, per
uno 0 non trasmette nulla.

.. list-table::
   :header-rows: 1

   * - DATA trasmettitore
     - Portante
     - DATA ricevitore
   * - HIGH (1)
     - attiva
     - HIGH (1)
   * - LOW (0)
     - spenta
     - LOW (0)

Il trasmettitore agisce come interruttore della portante. Il microcontrollore
determina i tempi dei bit. Il ricevitore restituisce il segnale demodulato
sul pin DATA.

I moduli
~~~~~~~~

Il gruppo contiene due schede. I valori riportati derivano dai dati dei
produttori e possono variare tra moduli e condizioni operative.

.. list-table::
   :header-rows: 1

   * - Proprietà
     - Trasmettitore
     - Ricevitore
   * - Frequenza
     - 433,92 MHz
     - 433,92 MHz
   * - Modulazione
     - ASK/OOK
     - ASK/OOK
   * - Alimentazione
     - 2,0-3,6 V
     - 2,2-5 V

- Trasmettitore: potenza nominale superiore a 11 dBm; data rate fino a
  20 kbit/s.
- Ricevitore: sensibilità nominale circa -108 dBm.

La sensibilità dipende dal data rate e dalle condizioni di misura e non
garantisce una portata specifica.

Pinout
~~~~~~

Posizione e sigle dei pin differiscono tra schede. Controlla sempre le
indicazioni sui tuoi moduli prima del cablaggio. Alcune schede usano ``DAT``
anziché ``DATA`` o ``+`` e ``-`` anziché ``VCC`` e ``GND``.

Trasmettitore
^^^^^^^^^^^^^

.. list-table::
   :header-rows: 1

   * - Pin
     - Funzione
   * - ``VCC``
     - Alimentazione, solo 2,0-3,6 V
   * - ``GND``
     - Massa
   * - ``DATA``
     - Ingresso dati (HIGH = portante attiva)
   * - ``ANT``
     - Contatto per antenna
   * - ``EN``
     - Pin enable opzionale; verificare la funzione specifica

Non alimentare il trasmettitore a 5 V. Se il modulo ha un pin ``EN``,
configuralo solo secondo la documentazione della scheda.

Ricevitore
^^^^^^^^^^

.. list-table::
   :header-rows: 1

   * - Pin
     - Funzione
   * - ``VCC``
     - Alimentazione, 2,2-5 V
   * - ``GND``
     - Massa
   * - ``DATA``
     - Uscita dati (due pin)
   * - ``ANT``
     - Contatto per antenna

I pin DATA del ricevitore sono collegati internamente. Usarne uno solo.
L'uscita dati può raggiungere la tensione di alimentazione del ricevitore.

Collegamento al microcontrollore
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La scheda trasmittente invia i messaggi e quella ricevente li riceve: servono
quindi due schede. La tabella mostra il cablaggio per Arduino Uno e ESP32
classico.

.. list-table::
   :header-rows: 1

   * - Modulo
     - Pin
     - Arduino Uno
     - ESP32
   * - Trasmettitore
     - ``VCC``
     - 3,3 V
     - 3V3
   * - Trasmettitore
     - ``GND``
     - GND
     - GND
   * - Trasmettitore
     - ``DATA``
     - Pin 12 (divisore di tensione)
     - GPIO 7
   * - Ricevitore
     - ``VCC``
     - 5 V
     - 3V3
   * - Ricevitore
     - ``GND``
     - GND
     - GND
   * - Ricevitore
     - ``DATA``
     - Pin 11
     - GPIO 16

.. warning::

   Non alimentare mai il trasmettitore a 5 V. La tensione nominale del fornitore
   è normalmente da 2,0 a 3,6 V.

.. warning::

   I pin Arduino Uno emettono 5 V. Inserisci un divisore di tensione prima
   dell'ingresso DATA del trasmettitore: 1 kOhm in serie tra Pin 12 e DATA,
   poi 2 kOhm da DATA a GND. La tensione in ingresso è circa
   ``5 V * 2 kOhm / (1 kOhm + 2 kOhm) = 3,33 V``.

.. warning::

   I GPIO dell'ESP32 classico non tollerano 5 V. Alimenta il ricevitore a
   3V3: con alimentazione a 5 V il pin DATA può arrivare a 5 V e danneggiare
   l'ESP32.

Tutti i moduli devono avere GND comune con il rispettivo microcontrollore.

Trasmissione dati wireless
~~~~~~~~~~~~~~~~~~~~~~~~~~

Senza trasmettitore attivo il pin DATA del ricevitore mostra in genere rumore:
variazioni casuali invece di un livello LOW stabile. Un ricevitore ASK richiede
anche impulsi di sincronizzazione all'inizio e un numero bilanciato di bit 0 e
1 (DC balance). I bit grezzi non sono quindi sufficienti. RadioHead fornisce
un protocollo che gestisce:

.. list-table::
   :header-rows: 1

   * - Compito
     - Soluzione RadioHead
   * - Trovare l'inizio
     - Preambolo e simbolo di avvio
   * - Bilanciare bit 0 e 1
     - Codifica 4-a-6 bit
   * - Rilevare errori
     - Checksum CRC-16

Una normale uscita UART/Serial non è adatta direttamente al collegamento radio
perché non offre impulsi di sincronizzazione né bit bilanciati. Questo esempio
non prevede conferme di ricezione.

Antenne e portata
~~~~~~~~~~~~~~~~~

Senza un'antenna adeguata la portata è fortemente ridotta e imprevedibile.
Collega un filo o un'antenna a molla al pad ``ANT`` di ciascun modulo.

Un semplice filo è lungo circa un quarto della lunghezza d'onda. Per
433,92 MHz:

.. code-block:: text

   Lunghezza d'onda = 300.000 km/s / 433,92 MHz = circa 69,1 cm
   Quarto d'onda    = 69,1 cm / 4               = circa 17,3 cm

La portata reale dipende da antenna, montaggio e ambiente. Pareti, metallo e
altri dispositivi a 433 MHz possono ridurla molto.

Esempi
------

Servono:

- Due schede microcontrollore, una trasmittente e una ricevente
- Un gruppo trasmettitore/ricevitore a 433 MHz
- Due antenne, ognuna con circa 17,3 cm di filo oppure a molla
- Cavetti e breadboard
- Con Arduino Uno: resistenze da 1 kOhm e 2 kOhm

Installare la libreria
~~~~~~~~~~~~~~~~~~~~~~

Apri il Library Manager nell'IDE Arduino, cerca **RadioHead** di Mike McCauley
e installa la libreria. Gli sketch seguenti sono compatibili con RadioHead
1.143.1.

La libreria non è compatibile con rc-switch: un ricevitore RadioHead non può
normalmente decodificare pacchetti creati per `rc-switch
<https://github.com/sui77/rc-switch>`__.

Sketch trasmittente
~~~~~~~~~~~~~~~~~~~

Lo sketch invia ``Hello`` una volta al secondo. Le costanti dei pin sono valide
per Arduino Uno. Per ESP32 usa ``RX_PIN = 4``, ``TX_PIN = 18`` e
``PTT_PIN = 10``. PTT è un pin GPIO usato da RadioHead come controllo ed resta
scollegato con questi moduli.

.. code-block:: cpp
   :caption: Trasmettitore: invia Hello una volta al secondo

   #include <RH_ASK.h>

   constexpr uint16_t BIT_RATE = 2000;
   constexpr uint8_t RX_PIN = 11;
   constexpr uint8_t TX_PIN = 12;
   constexpr uint8_t PTT_PIN = 10;

   RH_ASK driver(BIT_RATE, RX_PIN, TX_PIN, PTT_PIN);

   void setup()
   {
       Serial.begin(9600);
       if (!driver.init()) {
           Serial.println("RadioHead init failed");
           while (true) {
               delay(1000);
           }
       }
   }

   void loop()
   {
       const uint8_t msg[] = "Hello";
       driver.send(msg, sizeof(msg) - 1);
       driver.waitPacketSent();
       delay(1000);
   }

Sketch ricevitore
~~~~~~~~~~~~~~~~~

Il ricevitore controlla i pacchetti in ogni passaggio di ``loop()`` e stampa i
messaggi validi nel Monitor Seriale a 9600 baud.

.. code-block:: cpp
   :caption: Ricevitore: stampa i messaggi ricevuti

   #include <RH_ASK.h>

   constexpr uint16_t BIT_RATE = 2000;
   constexpr uint8_t RX_PIN = 11;
   constexpr uint8_t TX_PIN = 12;
   constexpr uint8_t PTT_PIN = 10;

   RH_ASK driver(BIT_RATE, RX_PIN, TX_PIN, PTT_PIN);

   void setup()
   {
       Serial.begin(9600);
       if (!driver.init()) {
           Serial.println("RadioHead init failed");
           while (true) {
               delay(1000);
           }
       }
   }

   void loop()
   {
       uint8_t buf[RH_ASK_MAX_MESSAGE_LEN];
       uint8_t len = sizeof(buf);

       if (driver.recv(buf, &len)) {
           Serial.print("Received: ");
           Serial.write(buf, len);
           Serial.println();
       }
   }

Funzioni principali
~~~~~~~~~~~~~~~~~~~

``RH_ASK driver(BIT_RATE, RX_PIN, TX_PIN, PTT_PIN)``
   Imposta velocità e pin. Trasmettitore e ricevitore devono usare la stessa
   velocità.

``driver.init()``
   Avvia RadioHead e restituisce ``false`` se l'inizializzazione fallisce.

``driver.send(data, len)`` e ``driver.waitPacketSent()``
   Invia un messaggio e attende il termine della trasmissione.

``driver.recv(buf, &len)``
   È non bloccante e restituisce ``true`` per un messaggio completo con checksum
   valido. All'inizio ``len`` contiene la dimensione del buffer; dopo contiene
   la lunghezza ricevuta.

Errori comuni
-------------

.. warning::

   Alimentare il trasmettitore a 5 V o applicare un segnale dati a 5 V può
   danneggiarlo. Usa 3,3 V e, con Arduino Uno, il divisore di tensione.

.. warning::

   Alimentare il ricevitore a 5 V su ESP32 può portare DATA a 5 V e danneggiare
   l'ESP32. Usa 3,3 V.

.. warning::

   Collegamento GND mancante: ogni modulo deve avere GND collegato al proprio
   microcontrollore.

.. tip::

   Il rumore sui pin DATA è normale. Usa RadioHead con inquadramento e checksum
   invece di leggere il pin direttamente.

.. warning::

   Chiamare ``recv()`` troppo raramente può causare la perdita di pacchetti.
   Evita lunghe chiamate ``delay()`` nel ciclo del ricevitore.

.. warning::

   Su Arduino Uno RadioHead usa il Timer 1 per impostazione predefinita. Può
   interferire con ``analogWrite()`` sui pin 9 e 10 oppure con la libreria Servo.

Esercizi
--------

#. Sostituisci ``Hello`` con un contatore creato con ``snprintf()``. Controlla
   se il ricevitore perde numeri.
#. Alterna ``ON`` e ``OFF`` e accendi un LED sul ricevitore.
#. Misura la portata senza antenna, con fili da 17,3 cm e con antenne a molla.
#. Osserva DATA con un analizzatore logico e confronta rumore e trasmissione.

Riepilogo
---------

I moduli a 433 MHz realizzano una trasmissione ASK/OOK unidirezionale. Il
trasmettitore opera da 2,0 a 3,6 V, il ricevitore da 2,2 a 5 V. Arduino Uno
richiede quindi un divisore di tensione sull'ingresso dati del trasmettitore.
RadioHead gestisce inquadramento, codifica bilanciata e verifica del checksum.
Questo esempio non offre conferme di ricezione né crittografia.

Vedi anche
----------

- `Documentazione RadioHead <https://www.airspayce.com/mikem/arduino/RadioHead/>`__
- `rc-switch <https://github.com/sui77/rc-switch>`__
- `Ricevitore RX470-4 <https://qiachip.github.io/qiachip/RX470-4/QIACHIP_RX470-4/>`__
- `Trasmettitore WL102-341 <https://qiachip.github.io/qiachip/WL102-341/QIACHIP_WL102-341/>`__
