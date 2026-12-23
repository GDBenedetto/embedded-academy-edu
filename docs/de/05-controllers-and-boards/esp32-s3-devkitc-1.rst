.. _cb-esp32-s3-devkitc-1:

ESP32-S3-DevKitC-1
==================

Überblick
---------

Das ESP32-S3-DevKitC-1 ist ein Entwicklungsboard mit einem ESP32-S3-WROOM-Modul.
Die meisten GPIO-Pins des Moduls sind über zwei Stiftleisten herausgeführt.
Peripheriegeräte lassen sich so mit Jumper-Kabeln oder auf einem Breadboard
anschließen.

Pinout
------

.. figure:: images/esp32-s3-pinout.jpg
   :alt: Pinout-Diagramm des ESP32-S3-DevKitC-1
   :target: ../../_images/esp32-s3-pinout.jpg
   :width: 100%

   Pinout des ESP32-S3-DevKitC-1. Klicke auf das Bild, um es in voller Größe
   zu öffnen.

Das Diagramm zeigt die GPIO-Pins und ihre alternativen Funktionen sowie die
Anschlüsse für Stromversorgung und Masse. Ein GPIO kann mehrere Funktionen
unterstützen, etwa digitale Ein- und Ausgabe, Analogeingang, Touch-Erkennung
oder eine serielle Schnittstelle. Diese Funktionen teilen sich Pins. Prüfe
daher, welche Pinbelegung dein Projekt benötigt.

Welche Pins verfügbar sind, hängt auch vom tatsächlich verbauten Modul ab. Bei
Modulen mit Octal-SPI-Speicher können zum Beispiel GPIO35, GPIO36 und GPIO37
intern für Flash oder PSRAM verwendet werden. Die Pins ``3V3`` und ``5V`` sind
Versorgungsanschlüsse, keine GPIOs. Lege kein 5-V-Signal direkt an einen GPIO.

Arduino IDE einrichten
----------------------

Um die ESP32-Boardunterstützung über den Boardverwalter zu installieren,
öffne in der Arduino IDE die Einstellungen und füge diese offizielle
Boardverwalter-URL von Espressif unter **Zusätzliche Boardverwalter-URLs** ein:

.. code-block:: text

   https://espressif.github.io/arduino-esp32/package_esp32_index.json

Installiere anschließend im Boardverwalter das Paket **esp32** von Espressif
Systems und wähle unter **Werkzeuge > Board** das passende ESP32-S3-Board aus.
Weitere URLs kannst du durch Kommas getrennt eintragen. Weitere Einzelheiten
stehen in der `Installationsanleitung von Espressif
<https://docs.espressif.com/projects/arduino-esp32/en/latest/installing.html>`_.

Offizielle Dokumentation
------------------------

Die vollständigen Tabellen der Stiftleisten, Informationen zu Platinenrevisionen
und weitere Hardwaredetails enthält Espressifs
`ESP32-S3-DevKitC-1-Anleitung v1.0
<https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitc-1/user_guide_v1.0.html>`_.
