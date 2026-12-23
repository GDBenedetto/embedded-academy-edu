.. _wc-433-mhz-rf-transmitter-and-receiver:

433-MHz-RF-Sender und -Empfänger
================================

.. rubric:: Lernziele

- Das Funktionsprinzip der 433-MHz-Module mit ASK/OOK-Modulation erklären.
- Die Pins von Sender und Empfänger zuordnen.
- Beide Module sicher an einen Arduino Uno oder einen ESP32 anschließen.
- Mit der Bibliothek RadioHead eine Textnachricht senden und empfangen.

Überblick
---------

Ein 433-MHz-Set überträgt Daten drahtlos von einem Mikrocontroller zu einem
anderen. Es besteht aus einem **Sender** und einem **Empfänger**, die beide auf
433,92 MHz arbeiten. Die Module brauchen nur wenige Leitungen. Typische
Anwendungen sind Funkfernbedienungen, Wetter- und Temperatursensoren oder
Türkontakte.

Die Module haben Grenzen, die du bei der Planung kennen solltest:

- Bei dieser Verdrahtung gibt es keine Empfangsbestätigung (ACK). Der Sender
  erfährt nicht, ob eine Nachricht angekommen ist.
- Die Module selbst bieten keine Verschlüsselung. Eine passende Empfangsstation
  in Reichweite kann die Funkübertragung grundsätzlich mithören und aufzeichnen.
- Sie sind deshalb nicht für sicherheitskritische Aufgaben wie Türschlösser
  oder Alarmanlagen geeignet.
- Die Reichweite hängt stark von Antenne und Umgebung ab.

.. note::

   Der Bereich 433,05 bis 434,79 MHz ist in Europa ein ISM-Band. Für die
   Nutzung gelten Vorgaben zu Sendeleistung und Sendedauer. Informiere dich
   über die Regeln deines Landes, bevor du die Module betreibst.

Grundlagen
----------

ASK/OOK-Modulation
~~~~~~~~~~~~~~~~~~

Die Module übertragen Daten per **ASK** (*Amplitude Shift Keying*): Der Sender
schaltet die Amplitude eines Funkträgers zwischen zwei Werten um. Die
einfachste Form ist **OOK** (*On-Off Keying*): Für eine 1 sendet der Sender den
Träger, für eine 0 sendet er nichts.

.. list-table::
   :header-rows: 1

   * - Sender-DATA
     - Funkträger
     - Empfänger-DATA
   * - HIGH (1)
     - an
     - HIGH (1)
   * - LOW (0)
     - aus
     - LOW (0)

Der Sender wirkt also wie ein Schalter für den Funkträger. Die Bitzeiten
bestimmt der Mikrocontroller. Der Empfänger gibt das demodulierte Signal am
DATA-Pin aus. Die Tabelle beschreibt den Idealfall: Ohne Sendersignal liefert
der Empfänger Rauschen (siehe Abschnitt Drahtlose Datenübertragung).

Die Module
~~~~~~~~~~

Das Set enthält zwei Platinen. Die folgenden Werte beruhen auf den
Anbieterangaben und können je nach Modul und Betriebsbedingungen abweichen.

.. list-table::
   :header-rows: 1

   * - Eigenschaft
     - Sender
     - Empfänger
   * - Frequenz
     - 433,92 MHz
     - 433,92 MHz
   * - Modulation
     - ASK/OOK
     - ASK/OOK
   * - Versorgungsspannung
     - 2,0 bis 3,6 V
     - 2,2 bis 5 V

- Sender: angegebene Sendeleistung über 11 dBm, Datenrate bis 20 kBit/s.
- Empfänger: angegebene Empfindlichkeit ca. -108 dBm.

Die Empfängerempfindlichkeit hängt unter anderem von Datenrate und
Messbedingungen ab. Der Wert ist kein Versprechen für eine bestimmte
Reichweite.

Der Empfänger RX470-4 ist laut Anbieter ein **Superheterodyn-Empfänger**. Diese
Bauart setzt das Eingangssignal auf eine Zwischenfrequenz um und filtert es
dort. Sie ermöglicht eine bessere Frequenzselektion als ein einfacher
superregenerativer Empfänger. Auch dieser Empfänger braucht eine Antenne.

Pinbelegung
~~~~~~~~~~~

Anordnung und Beschriftung der Anschlüsse unterscheiden sich je nach Platine.
Prüfe deshalb vor dem Verdrahten immer den Aufdruck auf deinen Modulen. Manche
Platinen beschriften die Anschlüsse anders, zum Beispiel ``DAT`` statt
``DATA`` oder ``+`` und ``-`` statt ``VCC`` und ``GND``.

Sender
^^^^^^

.. list-table::
   :header-rows: 1

   * - Pin
     - Funktion
   * - ``VCC``
     - Versorgung, nur 2,0 bis 3,6 V
   * - ``GND``
     - Masse
   * - ``DATA``
     - Dateneingang (HIGH = Träger an)
   * - ``ANT``
     - Antennenanschluss (Lötpad)
   * - ``EN``
     - Zusatzpin; Funktion und Pegel prüfen

Die Bezeichnung ``EN`` deutet auf einen Freigabeeingang hin; Funktion und
erforderlicher Pegel sind für dieses Modul aber nicht verlässlich bestätigt.
Verbinde den Pin nur nach der Dokumentation deiner konkreten Platine.

Empfänger
^^^^^^^^^

.. list-table::
   :header-rows: 1

   * - Pin
     - Funktion
   * - ``VCC``
     - Versorgung, 2,2 bis 5 V
   * - ``GND``
     - Masse
   * - ``DATA``
     - Datenausgang (zwei Pins)
   * - ``ANT``
     - Antennenanschluss (Lötpad)

Die beiden ``DATA``-Pins des Empfängers sind intern verbunden. Nutze nur einen
davon.
Der Pegel am ``DATA``-Ausgang kann bis zur Versorgungsspannung des Empfängers
reichen.

Anschluss an den Mikrocontroller
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Der Sender hängt an dem Mikrocontroller, der Nachrichten verschickt, der
Empfänger an dem, der sie empfängt. Du brauchst also zwei Boards. Die Tabelle
zeigt die Verdrahtung für den Arduino Uno und ein ESP32-DevKit mit klassischem
ESP32. Die Pins entsprechen den Konstanten im Beispiel weiter unten.

.. list-table::
   :header-rows: 1

   * - Modul
     - Pin
     - Arduino Uno
     - ESP32
   * - Sender
     - ``VCC``
     - 3,3 V
     - 3V3
   * - Sender
     - ``GND``
     - GND
     - GND
   * - Sender
     - ``DATA``
     - Pin 12 (über Spannungsteiler)
     - GPIO 7
   * - Empfänger
     - ``VCC``
     - 5 V
     - 3V3
   * - Empfänger
     - ``GND``
     - GND
     - GND
   * - Empfänger
     - ``DATA``
     - Pin 11
     - GPIO 16

.. warning::

   Der Sender verträgt laut Anbieterangabe höchstens 3,6 V. Betreibe ``VCC``
   niemals mit 5 V, auch wenn manche Anleitungen das für andere 433-MHz-Sender
   zeigen.

   Der Empfänger PIN 4 und PIN 5 (DOATA) vertragen beides, da ihre Ausgangsspannung direkt der angelegten
   Versorgungsspannung (VCC) entspricht. Da die beiden Pins nur Daten ausgeben (Output) und
   nichts empfangen, richten sie sich nach der Stromversorgung des Moduls.

.. warning::

   Ein Arduino Uno gibt an seinen Pins 5 V aus. Das ist für den Dateneingang
   des Senders zu viel. Schalte einen Spannungsteiler dazwischen: 1 kOhm in
   Reihe zwischen Pin 12 und ``DATA`` und 2 kOhm zwischen ``DATA`` und GND.
   Die Spannung am Eingang beträgt dann
   ``5 V * 2 kOhm / (1 kOhm + 2 kOhm) = ca. 3,3 V``.

.. tip::

   Hast du keinen 2-kOhm-Widerstand, nimm drei gleiche Widerstände (zum
   Beispiel 1 kOhm): einen in Reihe und zwei hintereinander gegen GND.

.. warning::

   Die GPIOs des klassischen ESP32 sind nicht 5-V-tolerant. Betreibe den
   Empfänger dort deshalb mit 3V3. Bei 5 V Versorgung kann der Pegel am
   ``DATA``-Pin bis 5 V reichen und den ESP32 beschädigen.

Verdrahtung am Arduino Uno:

.. code-block:: text

   Arduino Uno              Sender
   -----------              ------
   Pin 12 --[ 1 kOhm ]--+--- DATA
                        |
                    [ 2 kOhm ]
                        |
   GND -----------------+--- GND
   3,3 V ------------------- VCC

 ==========================================

   Arduino Uno              Empfänger
   -----------              ----------
   Pin 11 ------------------- DATA
   5 V ---------------------- VCC
   GND ---------------------- GND

Falls dein Sender einen ``EN``-Pin hat, beschalte ihn nur nach der
Dokumentation genau dieses Moduls. Am genannten ESP32-DevKit sind die
Datenleitungen direkt verbunden; ein Spannungsteiler ist dort nicht
erforderlich. Prüfe bei anderen ESP32-Boards die Pinbelegung und
Spannungsgrenzen des konkreten Modells. Alle Module brauchen außerdem eine
gemeinsame Masse (GND) mit ihrem Mikrocontroller.

Drahtlose Datenübertragung
~~~~~~~~~~~~~~~~~~~~~~~~~~

Ist kein Sender aktiv, liegt am ``DATA``-Pin des Empfängers meist Rauschen an:
zufällige Pegelwechsel statt eines ruhigen LOW-Pegels. Außerdem braucht ein
ASK-Empfänger zu Beginn einer Übertragung einige Trainingsimpulse, um sich auf
den Sender einzustellen, und eine ausgeglichene Anzahl von 0- und 1-Bits
(DC-Balance), damit sein Schaltpegel stabil bleibt. Rohe Bits reichen deshalb
nicht aus. Es braucht ein Protokoll, das die Bibliothek **RadioHead**
übernimmt:

.. list-table::
   :header-rows: 1

   * - Aufgabe
     - Lösung in RadioHead
   * - Empfänger einstellen, Anfang finden
     - Präambel und Startsymbol
   * - Gleich viele 0- und 1-Bits
     - 4-zu-6-Bit-Kodierung
   * - Übertragungsfehler erkennen
     - Prüfsumme (CRC-16)

RadioHead sendet vor jeder Nachricht eine Präambel aus 36 Bit (Wechselfolge von
1 und 0) und ein Startsymbol aus 12 Bit. Danach folgen unter anderem Nutzdaten
und Prüfsumme. Nachrichten mit falscher Prüfsumme verwirft der Empfänger. Du
rufst ``send()`` und ``recv()`` auf, den Rest erledigt die Bibliothek.

Eine normale UART (``Serial``) eignet sich nicht direkt für die Funkstrecke,
weil sie weder Trainingsimpulse noch ausgeglichene Bits liefert. Eine
Empfangsbestätigung gibt es in diesem Beispiel nicht. Wiederholungen können
die Chance auf Empfang erhöhen, bestätigen aber nicht, dass die Nachricht
angekommen ist.

Antenne und Reichweite
~~~~~~~~~~~~~~~~~~~~~~

Ohne geeignete Antenne ist die Reichweite stark reduziert und unvorhersehbar.
Verbinde das ``ANT``-Pad von Sender und Empfänger mit je einem Stück Draht oder
mit der Federantenne aus dem Set.

Eine einfache Drahtantenne ist ungefähr ein Viertel der Wellenlänge lang. Für
433,92 MHz ergibt sich folgende Näherung:

.. code-block:: text

   Wellenlänge        = 300 000 km/s / 433,92 MHz = ca. 69,1 cm
   Viertelwellenlänge = 69,1 cm / 4               = ca. 17,3 cm

Die tatsächliche Reichweite hängt stark von Antenne, Montage und Umgebung ab.
Wände, Metall und andere 433-MHz-Geräte können sie deutlich verringern.

Beispiele
---------

Du brauchst:

- zwei Mikrocontroller-Boards (Arduino Uno oder ESP32), eines für den Sender
  und eines für den Empfänger
- das Set aus Sender- und Empfängermodul
- zwei Antennen (je 17,3 cm Draht oder die Federantenne aus dem Set)
- Jumperkabel und ein Breadboard
- nur am Arduino Uno: je einen Widerstand mit 1 kOhm und 2 kOhm

Bibliothek installieren
~~~~~~~~~~~~~~~~~~~~~~~

Öffne in der Arduino IDE den Library Manager (Bibliotheksverwalter), suche nach
**RadioHead** (Autor: Mike McCauley) und installiere die Bibliothek. Sie
übernimmt Präambel, Kodierung und Prüfsumme und erzeugt die Bitzeiten mit einem
Timer-Interrupt.

.. note::

   Die Sketche kompilieren mit RadioHead 1.143.1 für Arduino Uno und ESP32.

**Abgrenzung zu rc-switch:** RadioHead eignet sich für eigene Nachrichten
zwischen Mikrocontrollern und ergänzt sie um Präambel, Kodierung und Prüfsumme.
`rc-switch <https://github.com/sui77/rc-switch>`__ wird vor allem für die
Codes und Protokolle von Funksteckdosen und Fernbedienungen verwendet. Die
Bibliotheken sind nicht direkt miteinander kompatibel: Ein Empfänger kann
Nachrichten der jeweils anderen Bibliothek nicht einfach dekodieren. Dieses
Beispiel verwendet RadioHead.

Sender-Sketch
~~~~~~~~~~~~~

Der Sketch sendet jede Sekunde den Text ``Hello``. Die Pin-Konstanten gelten
für den Arduino Uno. Für den ESP32 verwendest du ``RX_PIN = 4``,
``TX_PIN = 18`` und ``PTT_PIN = 10``.

**Anmerkung:** PTT_PIN ist kein Anschluss des Funkmoduls. Es ist ein zusätzlicher GPIO des ESP32, den RadioHead zur Steuerung eines Senders verwenden kann.


.. code-block:: cpp
   :caption: Sender: sendet jede Sekunde Hello

   #include <RH_ASK.h>

   constexpr uint16_t BIT_RATE = 2000;  // Übertragungsrate in Bit/s
   constexpr uint8_t RX_PIN = 11;       // Empfänger-DATA (hier ungenutzt)
   constexpr uint8_t TX_PIN = 12;       // Sender-DATA
   constexpr uint8_t PTT_PIN = 10;      // von RadioHead geschaltet, unbelegt (hier ungenutzt)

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
       driver.waitPacketSent();  // wartet, bis die Nachricht gesendet wurde
       delay(1000);
   }

Empfänger-Sketch
~~~~~~~~~~~~~~~~

Der Empfänger prüft in jedem Durchlauf von ``loop()``, ob eine Nachricht
angekommen ist, und gibt sie im Serial Monitor aus (9600 Baud).

.. code-block:: cpp
   :caption: Empfänger: gibt empfangene Nachrichten aus

   #include <RH_ASK.h>

   constexpr uint16_t BIT_RATE = 2000;  // Übertragungsrate in Bit/s
   constexpr uint8_t RX_PIN = 11;       // Empfänger-DATA
   constexpr uint8_t TX_PIN = 12;       // Sender-DATA (hier ungenutzt)
   constexpr uint8_t PTT_PIN = 10;      // von RadioHead geschaltet, unbelegt (hier ungenutzt)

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

       // Nicht blockierend: true bei Nachricht mit gültiger Prüfsumme
       if (driver.recv(buf, &len)) {
           Serial.print("Received: ");
           Serial.write(buf, len);
           Serial.println();
       }
   }

Wenn alles richtig verdrahtet ist, erscheint im Serial Monitor des Empfängers
etwa jede Sekunde:

.. code-block:: text

   Received: Hello

Die wichtigsten Aufrufe
~~~~~~~~~~~~~~~~~~~~~~~

``RH_ASK driver(BIT_RATE, RX_PIN, TX_PIN, PTT_PIN)``
   Legt Übertragungsrate und Pins fest. Sender und Empfänger müssen dieselbe
   Rate verwenden. RadioHead schaltet den PTT-Pin beim Senden auf HIGH. Er muss
   nicht angeschlossen werden, darf aber nicht anderweitig belegt sein.

``driver.init()``
   Startet den Timer-Interrupt, der die Bits ausgibt und abtastet. Gibt
   ``false`` zurück, wenn die Initialisierung fehlschlägt.

``driver.send(data, len)`` und ``driver.waitPacketSent()``
   Senden eine Nachricht (höchstens ``RH_ASK_MAX_MESSAGE_LEN`` = 60 Byte) und
   warten, bis sie vollständig gesendet ist.

``driver.recv(buf, &len)``
   Liefert ``true``, wenn eine vollständige Nachricht mit gültiger Prüfsumme
   vorliegt, und kopiert sie nach ``buf``. Der Aufruf blockiert nicht. ``len``
   muss vorher die Puffergröße enthalten und enthält danach die Länge der
   Nachricht.

Häufige Fehler
--------------

.. warning::

   Der Sender wurde mit 5 V betrieben oder bekommt einen 5-V-Pegel am
   Dateneingang: Das kann das Modul beschädigen. Verwende 3,3 V und am
   Arduino Uno den Spannungsteiler.

.. warning::

   Der Empfänger am ESP32 wird mit 5 V versorgt: Dann kann der Pegel am
   ``DATA``-Pin bis 5 V reichen und den ESP32 beschädigen.

.. warning::

   Die Masseverbindung fehlt: Jedes Modul braucht GND-Verbindung zu seinem
   Mikrocontroller. Ohne sie kommen keine brauchbaren Signale an.

.. tip::

   Ohne geeignete Antenne ist die Reichweite stark reduziert und
   unvorhersehbar. Teste mit je etwa 17,3 cm Draht an Sender und Empfänger.

.. tip::

   Rauschen statt Daten: Wer den ``DATA``-Pin direkt ausliest, sieht im
   Leerlauf zufällige Pegelwechsel. Das ist normal. Verwende die Bibliothek mit
   Präambel und Prüfsumme.

.. warning::

   ``recv()`` wird zu selten aufgerufen: Ein langes ``delay()`` im Empfänger
   kann dazu führen, dass weitere Nachrichten verpasst werden.

.. warning::

   Timer-Konflikt am Arduino Uno: RadioHead belegt standardmäßig Timer 1.
   ``analogWrite()`` an den Pins 9 und 10 und die Servo-Bibliothek lassen sich
   dann nicht gleichzeitig verwenden.

.. tip::

   Beim klassischen ESP32 sind GPIOs 6 bis 11 meist mit dem Flash-Speicher
   verbunden; einige weitere Pins beeinflussen den Start des Chips
   (Strapping-Pins). Die Belegung unterscheidet sich zwischen ESP32-Modellen.
   Prüfe das Datenblatt deines Boards, bevor du Pins auswählst.

Übungen
-------

#. Sende statt ``Hello`` einen Zähler, zum Beispiel ``Count: 42``, erzeugt mit
   ``snprintf()``. Prüfe am Empfänger, ob Nummern fehlen.
#. Sende abwechselnd die Texte ``ON`` und ``OFF`` und schalte am Empfänger eine
   LED entsprechend ein und aus. Der Puffer ``buf`` ist nicht mit einem
   Nullzeichen abgeschlossen. Berücksichtige daher ``len`` beim Vergleich.
#. Miss die Reichweite in deiner Umgebung ohne Antenne, mit 17,3 cm Draht und
   mit der Federantenne. Notiere jeweils die Entfernung, ab der keine
   Nachrichten mehr ankommen.
#. Beobachte den ``DATA``-Pin mit einem Logikanalysator, einmal bei
   ausgeschaltetem und einmal bei sendendem Sender. Vergleiche das Rauschen im
   Leerlauf mit dem übertragenen Signal.

Zusammenfassung
---------------

433-MHz-Module übertragen Daten per ASK/OOK in nur einer Richtung. Der Sender
verträgt 2,0 bis 3,6 V, der Empfänger 2,2 bis 5 V. Am Arduino Uno braucht der
Dateneingang des Senders deshalb einen Spannungsteiler, am ESP32 genügt die
direkte Verbindung mit 3,3 V. Ein gerader Draht von 17,3 cm ist eine einfache
Antenne. RadioHead hilft beim Erkennen des Nachrichtenanfangs und verwirft
Pakete mit Prüfsummenfehlern. In diesem Beispiel gibt es aber weder eine
Empfangsbestätigung noch Verschlüsselung. Für sicherheitskritische Aufgaben
sind diese Module nicht geeignet.

Siehe auch
----------

- `RadioHead-Dokumentation <https://www.airspayce.com/mikem/arduino/RadioHead/>`__
- `rc-switch <https://github.com/sui77/rc-switch>`__ für 433-MHz-Funksteckdosen und Fernbedienungen
- `RX470-4 (QIACHIP) Receiver <https://qiachip.github.io/qiachip/RX470-4/QIACHIP_RX470-4/>`__
- `WL102-341 (QIACHIP) Transmitter <https://qiachip.github.io/qiachip/WL102-341/QIACHIP_WL102-341/>`__
