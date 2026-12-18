Grundlagen von C
================

.. rubric:: Lernziele

- Erklären, warum C eine wichtige Sprache für eingebettete Systeme ist.
- Den Aufbau einer C-Quelldatei und eines C-Programms beschreiben.
- Den Weg vom Quellcode zur Firmware nachvollziehen.
- Ein erstes C-Programm schreiben, kompilieren und ausführen.

Überblick
----------

C ist eine kompilierte, statisch typisierte und prozedurale Sprache. Sie
ermöglicht den direkten Zugriff auf Speicher und Hardware und ist zugleich
auf verschiedene Prozessoren portierbar. Deshalb wird C häufig für
Mikrocontroller-Firmware, Betriebssystemkerne und Gerätetreiber verwendet.

Viele Hersteller-SDKs, etwa ESP-IDF und das Raspberry Pi Pico SDK, sind in C
geschrieben. Arduino-Sketches werden ebenfalls mit einem C/C++-Compiler
übersetzt.

Grundlagen
----------

Aufbau eines C-Programms
~~~~~~~~~~~~~~~~~~~~~~~~

Ein C-Programm besteht aus einer oder mehreren Quelldateien (``.c``) und
Headerdateien (``.h``). In einem Hosted-Programm beginnt die Ausführung bei
der Funktion ``main``.

.. code-block:: c
   :caption: hello.c

   #include <stdio.h>          /* Header einbinden */

   int main(void)              /* Programmeinstieg */
   {
       printf("Hallo, Embedded World!\n");
       return 0;               /* 0 bedeutet Erfolg */
   }

- ``#include`` bindet einen Header vor der Kompilierung ein.
- Anweisungen enden mit einem Semikolon ``;``.
- Blöcke stehen in geschweiften Klammern ``{ }``.
- Kommentare verwenden ``/* ... */`` oder ``// ...``.

Quell- und Headerdateien
~~~~~~~~~~~~~~~~~~~~~~~~

Header enthalten *Deklarationen* (was vorhanden ist); Quelldateien enthalten
*Definitionen* (wie es funktioniert). Include Guards verhindern, dass ein
Header mehrfach eingebunden wird.

.. code-block:: c
   :caption: led.h

   #ifndef LED_H
   #define LED_H

   void led_init(void);
   void led_toggle(void);

   #endif /* LED_H */

Vom Quellcode zur Firmware
~~~~~~~~~~~~~~~~~~~~~~~~~~

#. **Präprozessor** – verarbeitet ``#include``, ``#define`` und ``#if``.
#. **Compiler** – übersetzt jede ``.c``-Datei in eine Objektdatei (``.o``).
#. **Linker** – verbindet Objektdateien und Bibliotheken zu einer ausführbaren
   Datei (``.elf``) und ordnet Code und Daten den Speicheradressen des Ziels zu.
#. **Konvertierung und Upload** – die ``.elf``-Datei wird meist in ``.bin``
   oder ``.hex`` umgewandelt und auf den Mikrocontroller übertragen.

Auf einem PC wird für den Host kompiliert. Für Mikrocontroller nutzt man
einen *Cross-Compiler*, zum Beispiel ``arm-none-eabi-gcc`` oder ``avr-gcc``.

Hosted- und Freestanding-Umgebungen
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Ein PC-Programm läuft mit einem Betriebssystem (*hosted*). Firmware läuft
oft ohne Betriebssystem (*freestanding*): ``main`` kehrt nicht zurück, und
Funktionen wie ``printf`` fehlen oder geben Daten über eine serielle
Schnittstelle aus.

Beispiele
---------

Das erste Programm auf einem PC kompilieren und ausführen:

.. code-block:: console

   $ gcc -Wall -Wextra -std=c11 hello.c -o hello
   $ ./hello
   Hallo, Embedded World!

Ein typisches Bare-Metal-Programm bleibt in ``main``:

.. code-block:: c

   #include "led.h"

   int main(void)
   {
       led_init();
       for (;;) {
           led_toggle();
           delay_ms(500);     /* delay_ms wird vom Ziel-SDK bereitgestellt */
       }
   }

Häufige Fehler
---------------

.. warning::

   C prüft weder Array-Grenzen noch initialisiert es lokale Variablen
   automatisch. Ein Zugriff auf nicht initialisierte Variablen oder über das
   Array-Ende hinaus verursacht undefiniertes Verhalten.

.. tip::

   Beim Lernen immer Warnungen aktivieren (``-Wall -Wextra``) und als Fehler
   behandeln.

Übungen
--------

#. ``hello.c`` kompilieren und die Meldung ändern.
#. Das Programm in ``main.c``, ``greeting.c`` und ``greeting.h`` aufteilen
   und alle Dateien gemeinsam kompilieren.
#. Nur den Präprozessor ausführen (``gcc -E hello.c``) und die Ausgabe
   ansehen.

Zusammenfassung
---------------

C-Programme bestehen aus Quell- und Headerdateien und werden durch
Präprozessor, Compiler und Linker in Firmware übersetzt. Da C nah an der
Hardware arbeitet, ist der Programmierer für den sicheren Speicherzugriff
verantwortlich.

Siehe auch
----------

- :doc:`cpp-fundamentals`
- :doc:`variables-and-data-types`
- :doc:`../01-development-tools-and-workflow/build-systems`
