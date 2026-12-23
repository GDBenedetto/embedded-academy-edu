.. _wc-csv-control-messages:

Controllo con messaggi CSV
==========================

.. rubric:: Obiettivi di apprendimento

- Distinguere CSV come formato dati dalla trasmissione wireless.
- Spiegare un semplice formato di messaggio per velocità e sterzo.
- Individuare limiti e precauzioni di sicurezza di questo tipo di controllo.

Panoramica
----------

Un telecomando può inviare valori di controllo sotto forma di testo a un
modellino. Il ricevitore legge il messaggio, elabora i valori e controlla
motore e sterzo. Un modo per rappresentare più valori è CSV
(*Comma-Separated Values*): i valori sono separati da virgole.

CSV descrive la rappresentazione dei dati, non la trasmissione radio. Mittente
e ricevitore devono quindi usare un collegamento adatto, per esempio moduli
radio a 433 MHz, e concordare struttura e significato dei valori.

Concetti
--------

Trasmettere valori di controllo
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Il telecomando può rilevare la posizione di un joystick e convertirla in valori
di avanzamento e sterzo. Riunisce questi valori in un messaggio e li invia sul
collegamento radio. Il ricevitore legge il messaggio, lo verifica e applica
soltanto valori validi.

Entrambe le parti devono stabilire:

- Ordine e significato dei campi.
- Intervalli ammessi e significato di segni e zero.
- Come riconoscere un messaggio completo, per esempio tramite fine riga o
  delimitazione del pacchetto.
- Frequenza di invio e comportamento in caso di messaggi mancanti o non validi.

Fine dei messaggi
~~~~~~~~~~~~~~~~~

In un flusso continuo i messaggi possono susseguirsi. Mittente e ricevitore
possono concordare che ogni messaggio finisca con un line feed (**LF**, ``0x0A``),
normalmente scritto ``\n``. Quindi ``60,-20\n`` rappresenta i valori seguiti dal
carattere LF; ``\n`` non viene trasmesso come due caratteri di testo.

Un'altra convenzione è carriage return (**CR**, ``0x0D``) seguito da LF. Questa
sequenza è detta **CRLF** e si scrive normalmente ``\r\n``. La variante va
concordata da entrambi i dispositivi. NMEA 0183 usa CRLF.

Se la libreria radio fornisce già pacchetti completi, si può usare un messaggio
per pacchetto senza un ulteriore terminatore di riga.

NMEA 0183 oltre a CSV
~~~~~~~~~~~~~~~~~~~~~

NMEA 0183 è una specifica autonoma per la comunicazione tra dispositivi, per
esempio un ricevitore GNSS e una strumentazione di navigazione. I suoi messaggi
contengono anch'essi campi separati da virgole, ma applicano regole aggiuntive
per struttura e contenuto. Non è uno standard radio CSV né il formato di
controllo usato nell'esempio seguente.

Esempio
-------

Per un semplice formato di controllo con LF come terminatore:

.. code-block:: text

   60,-20\n

Qui ``\n`` rappresenta il carattere LF finale. Se entrambe le parti usano CRLF,
la rappresentazione è ``60,-20\r\n``. Le forme ``\n`` e ``\r\n`` rendono
visibili i caratteri di controllo; non devono essere trasmesse come testo.

Il primo campo rappresenta l'avanzamento e il secondo lo sterzo. Entrambi sono
interi da -100 a 100. Per l'avanzamento, un valore positivo indica avanti,
un valore negativo indica indietro e 0 indica arresto. Per lo sterzo, un valore
negativo indica sinistra, uno positivo destra e 0 indica dritto.

Il messaggio quindi richiede avanzamento con valore 60 e sterzo a sinistra con
valore -20. Questa associazione è arbitraria: i numeri non corrispondono a una
velocità o a un angolo di sterzo specifici.

Il formato permette esattamente due campi interi. Il CSV generale può contenere
campi tra virgolette con virgole o interruzioni di riga, che non sono previsti
in questo semplice formato di controllo.

Errori comuni
-------------

- **Confondere CSV con la radio:** le virgole non definiscono i limiti dei
  messaggi, non confermano la ricezione e non rilevano pacchetti corrotti.
- **Usare valori senza verifica:** controllare numero di campi, formato numerico
  e intervalli; arrestare il motore se il messaggio non è valido.
- **Supporre messaggi illimitati:** impostare una lunghezza massima. Scartare
  messaggi troppo lunghi o incompleti.
- **Ignorare la perdita del collegamento:** arrestare il motore se entro un
  timeout non arriva alcun messaggio valido.
- **Supporre protezioni automatiche:** CSV non fornisce rilevazione degli
  errori né protezione contro comandi non autorizzati.

Riepilogo
---------

CSV può rappresentare valori di controllo come testo separato da virgole.
Collegamento radio, struttura dei messaggi e comportamento in caso di errore
devono essere definiti separatamente.

Vedi anche
----------

- :doc:`433-mhz-rf-transmitter-and-receiver`
- `Comma-separated values <https://en.wikipedia.org/wiki/Comma-separated_values>`__
- `NMEA 0183 <https://en.wikipedia.org/wiki/NMEA_0183>`__
