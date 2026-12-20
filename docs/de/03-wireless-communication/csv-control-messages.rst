.. _wc-csv-control-messages:

Steuern mit CSV-Nachrichten
===========================

.. rubric:: Lernziele

- CSV als Datenformat von der drahtlosen Übertragung unterscheiden.
- Ein einfaches Nachrichtenformat für Fahr- und Lenkwerte erklären.
- Grenzen und Sicherheitsmaßnahmen einer solchen Steuerung benennen.

Überblick
---------

Eine Fernbedienung kann Steuerwerte als Text an ein Spielzeugauto senden.
Das Auto empfängt die Nachricht, liest die Werte und steuert damit Motor und
Lenkung. Eine Möglichkeit, mehrere Werte darzustellen, ist CSV
(*Comma-Separated Values*): Die Werte werden durch Kommas getrennt.

CSV beschreibt die Darstellung der Daten, nicht ihre Funkübertragung. Dafür
brauchen Fernbedienung und Auto eine geeignete Verbindung, zum Beispiel über
433-MHz-Funkmodule. Sender und Empfänger müssen zusätzlich vereinbaren, wie
die Nachrichten aufgebaut sind und was die einzelnen Werte bedeuten.

Grundlagen
----------

Steuerwerte übertragen
~~~~~~~~~~~~~~~~~~~~~~

Die Fernbedienung erfasst beispielsweise die Stellung eines Joysticks und
wandelt sie in Fahr- und Lenkwerte um. Diese Werte fasst sie zu einer Nachricht
zusammen und sendet sie über die Funkstrecke. Der Empfänger liest die Nachricht,
prüft sie und setzt gültige Werte für Motor und Lenkung um.

Für das eigene Nachrichtenformat müssen beide Seiten unter anderem festlegen:

- Reihenfolge und Bedeutung der Felder.
- Zulässige Wertebereiche und die Bedeutung von Vorzeichen und Null.
- Woran eine vollständige Nachricht erkannt wird, etwa an einem Zeilenende
  oder einer Paketgrenze.
- Wie oft gesendet wird und was bei ungültigen oder ausbleibenden Nachrichten
  geschieht.

Nachrichtenende
~~~~~~~~~~~~~~~

Bei einem Datenstrom können die Nachrichten direkt aufeinanderfolgen. Sender
und Empfänger können beispielsweise vereinbaren, dass jede Nachricht mit
einem Zeilenvorschub (Line Feed, **LF**, ``0x0A``) endet. Das Zeichen wird
häufig als ``\n`` geschrieben. Die Darstellung ``60,-20\n`` steht dann für
die Textwerte, gefolgt vom LF-Zeichen; ``\n`` selbst sind nicht zwei
übertragene Textzeichen.

Eine andere Vereinbarung ist der Wagenrücklauf (Carriage Return, **CR**,
``0x0D``), gefolgt von LF. Diese Zeichenfolge heißt **CRLF** und wird häufig
als ``\r\n`` geschrieben. Welche Variante gilt, müssen beide Seiten festlegen.
NMEA 0183 verwendet CRLF als Nachrichtenende.

Liefert die Funkbibliothek bereits vollständige Pakete, kann stattdessen eine
Nachricht pro Paket übertragen werden. Ein zusätzliches Zeilenende ist dann
nicht zwingend nötig.

NMEA 0183 (zusätzlich zu CSV)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

NMEA 0183 ist eine eigenständige Spezifikation für die Kommunikation zwischen
Geräten, zum Beispiel einem GNSS-Empfänger und einem Navigationsgerät. Ihre
Textnachrichten enthalten ebenfalls kommagetrennte Felder, besitzen aber
zusätzliche Regeln für Aufbau und Inhalt. NMEA 0183 ist weder ein
CSV-Funkstandard noch das Steuerformat des folgenden Beispiels.

Beispiel
--------

Für ein einfaches Steuerformat mit LF als Nachrichtenende könnte eine
Nachricht so dargestellt werden:

.. code-block:: text

   60,-20\n

``\n`` steht hier für das abschließende LF-Zeichen. Vereinbaren beide Seiten
stattdessen CRLF, lautet die Darstellung ``60,-20\r\n``. Die Schreibweisen
``\n`` und ``\r\n`` machen die Steuerzeichen sichtbar; sie sind nicht als
wörtlicher Text zu übertragen.

Das erste Feld steht hier für den Fahrwert, das zweite für den Lenkwert. Beide
sind ganze Zahlen von -100 bis 100. Beim Fahrwert bedeutet ein positiver Wert
vorwärts, ein negativer rückwärts und 0 Stillstand. Beim Lenkwert bedeutet ein
negativer Wert links, ein positiver rechts und 0 geradeaus.

Die Beispielnachricht fordert also Vorwärtsfahrt mit dem Fahrwert 60 und
Lenkung nach links mit dem Lenkwert -20 an. Diese Zuordnung ist frei gewählt;
die Zahlen stehen hier nicht für eine bestimmte Geschwindigkeit oder einen
bestimmten Lenkwinkel.

Das Beispiel erlaubt genau zwei ganzzahlige Felder. Allgemeines CSV kann auch
zitierte Felder mit Kommas oder Zeilenumbrüchen enthalten; solche Felder sind
in diesem einfachen Steuerformat nicht vorgesehen.

Häufige Fehler
--------------

- **CSV mit Funk verwechseln:** Kommas allein übertragen keine Daten und
  legen auch keine Nachrichtengrenzen oder Empfangsprüfung fest.
- **Ungeprüfte Werte verwenden:** Der Empfänger muss Feldanzahl, Zahlenformat
  und Wertebereiche prüfen und bei einer ungültigen Nachricht den Antrieb
  anhalten.
- **Unbegrenzte Nachrichten annehmen:** Lege eine maximale Nachrichtenlänge
  fest. Zu lange Nachrichten und Nachrichten, die nicht vollständig innerhalb
  einer festgelegten Zeit eintreffen, muss der Empfänger verwerfen.
- **Verbindungsverlust ignorieren:** Funknachrichten können verloren gehen.
  Der Empfänger sollte den Antrieb anhalten, wenn innerhalb einer festgelegten
  Zeit keine gültige Nachricht eintrifft.
- **Schutz automatisch voraussetzen:** CSV bietet weder Fehlererkennung noch
  Schutz vor fremden Steuerbefehlen. Dafür sind zusätzliche Maßnahmen nötig.

Übungen
-------

#. Welche Werte enthält die Nachricht ``-30,0`` nach der obigen Vereinbarung?
#. Lege fest, wie der Empfänger auf ``50,200`` und auf eine unterbrochene
   Funkverbindung reagieren soll.

Zusammenfassung
---------------

CSV kann Steuerwerte übersichtlich als kommagetrennten Text darstellen.
Funkverbindung, Nachrichtenaufbau und Verhalten bei Fehlern müssen getrennt
festgelegt werden.

Siehe auch
----------

- :doc:`433-mhz-rf-transmitter-and-receiver`
- `Comma-separated values <https://en.wikipedia.org/wiki/Comma-separated_values>`__
- `NMEA 0183 <https://en.wikipedia.org/wiki/NMEA_0183>`__
