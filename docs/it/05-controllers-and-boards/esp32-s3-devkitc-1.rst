.. _cb-esp32-s3-devkitc-1:

ESP32-S3-DevKitC-1
==================

Panoramica
----------

ESP32-S3-DevKitC-1 è una scheda di sviluppo basata su un modulo ESP32-S3-WROOM.
La maggior parte dei pin GPIO del modulo è disponibile su due file di pin; è
quindi possibile collegare periferiche con cavi jumper o su una
breadboard.

Pinout
------

.. figure:: images/esp32-s3-pinout.jpg
   :alt: Diagramma del pinout di ESP32-S3-DevKitC-1
   :target: ../../_images/esp32-s3-pinout.jpg
   :width: 100%

   Pinout di ESP32-S3-DevKitC-1. Fai clic sull'immagine per aprirla a grandezza
   naturale.

Il diagramma indica i pin GPIO e le loro funzioni alternative, oltre ai
collegamenti di alimentazione e massa. Un GPIO può supportare più funzioni,
come ingresso/uscita digitale, ingresso analogico, rilevamento touch o
un'interfaccia seriale. Queste funzioni condividono i pin: verifica quindi
l'assegnazione richiesta dal progetto.

La disponibilità dei pin può dipendere dal modulo installato sulla scheda. Per
esempio, nei moduli con memoria Octal SPI, GPIO35, GPIO36 e GPIO37 possono
essere usati internamente per la flash o la PSRAM. I pin ``3V3`` e ``5V`` sono
linee di alimentazione, non GPIO; non collegare direttamente un segnale a 5 V a
un GPIO.

Configurare l'IDE Arduino
-------------------------

Per installare il supporto per le schede ESP32 tramite il gestore schede, apri
le preferenze dell'IDE Arduino e inserisci l'URL ufficiale di Espressif nel
campo **URL aggiuntive per il Gestore schede**:

.. code-block:: text

   https://espressif.github.io/arduino-esp32/package_esp32_index.json

Installa quindi il pacchetto **esp32** di Espressif Systems nel gestore schede
e seleziona la scheda ESP32-S3 appropriata in **Strumenti > Scheda**. Separa
più URL con virgole. Per maggiori dettagli consulta la `guida di installazione
di Espressif
<https://docs.espressif.com/projects/arduino-esp32/en/latest/installing.html>`_.

Documentazione ufficiale
------------------------

Le tabelle complete dei connettori, le revisioni della scheda e altri dettagli
hardware sono disponibili nella
`guida Espressif ESP32-S3-DevKitC-1 v1.0
<https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitc-1/user_guide_v1.0.html>`_.
