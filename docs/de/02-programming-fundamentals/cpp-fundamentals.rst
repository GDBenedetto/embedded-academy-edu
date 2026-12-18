Grundlagen von C++
==================

.. rubric:: Lernziele

- Beschreiben, wie C++ die Sprache C erweitert.
- Namespaces, Referenzen, ``constexpr`` und einfache Klassen verwenden.
- Geeignete C++-Funktionen für Mikrocontroller erkennen.

Überblick
----------

C++ begann als „C mit Klassen“ und baut auf vielen C-Funktionen auf. Nicht
jedes gültige C-Programm lässt sich unverändert als C++ kompilieren. C++
ergänzt Klassen, Templates und Namespaces, die bei sorgfältigem Einsatz keinen
zusätzlichen Laufzeitaufwand erfordern. Arduino, PlatformIO-Projekte und viele
ESP32-Bibliotheken verwenden C++.

Grundlagen
----------

Unterschiede zu C
~~~~~~~~~~~~~~~~~

- Quelldateien verwenden ``.cpp``; Header meist ``.h`` oder ``.hpp``.
- ``bool``, ``true`` und ``false`` sind eingebaute Sprachbestandteile.
- Funktionen können überladen werden: gleicher Name, andere Parameter.
- Die Typprüfung ist strenger, zum Beispiel bei ``void*``.

Namespaces
~~~~~~~~~~

Namespaces gruppieren Namen und verhindern Konflikte zwischen Bibliotheken.

.. code-block:: cpp

   namespace motor {
       void start();
   }

   motor::start();

Referenzen
~~~~~~~~~~

Eine Referenz ist ein Alias für eine vorhandene Variable. Anders als ein
Zeiger kann sie nicht null sein und nicht auf ein anderes Objekt umgebogen
werden.

.. code-block:: cpp

   void increment(int& value)
   {
       value++;
   }

   int counter = 0;
   increment(counter);   // counter ist jetzt 1

Konstanten zur Compile-Zeit
~~~~~~~~~~~~~~~~~~~~~~~~~~~

``constexpr``-Werte werden zur Compile-Zeit berechnet. Sie sind eine
typsichere Alternative zu ``#define``; der Speicherort hängt von Ziel und
Toolchain ab.

.. code-block:: cpp

   constexpr int LED_PIN = 13;
   constexpr unsigned long BLINK_MS = 500;

Klassen
~~~~~~~

Eine Klasse fasst Daten (Member) und Funktionen (Methoden) zusammen. Der
Konstruktor initialisiert ein Objekt.

.. code-block:: cpp
   :caption: Led-Klasse für Arduino

   class Led {
   public:
       explicit Led(int pin) : pin_(pin) {}

       void begin() { pinMode(pin_, OUTPUT); }
       void on()    { digitalWrite(pin_, HIGH); }
       void off()   { digitalWrite(pin_, LOW); }

   private:
       int pin_;
   };

Klassen werden ausführlicher in :doc:`object-oriented-programming`
behandelt.

Beispiele
---------

.. code-block:: cpp
   :caption: Blinken mit einer Klasse

   constexpr int LED_PIN = 13;
   Led statusLed(LED_PIN);

   void setup()
   {
       statusLed.begin();
   }

   void loop()
   {
       statusLed.on();
       delay(500);
       statusLed.off();
       delay(500);
   }

Häufige Fehler
---------------

.. warning::

   Ausnahmen, RTTI und häufige dynamische Speicherreservierung (``new``,
   ``std::string``, ``std::vector``) vergrößern den Code und können den
   kleinen Heap eines Mikrocontrollers fragmentieren.

.. tip::

   C-Funktionen aus C++ müssen in ``extern "C" { ... }`` deklariert werden,
   damit der Linker die C-Symbolnamen findet.

Übungen
--------

#. Ein ``#define`` aus einem Sketch durch ``constexpr`` ersetzen.
#. Eine Funktion ``swap(int& a, int& b)`` schreiben und testen.
#. Die Klasse ``Led`` um eine Methode ``toggle()`` erweitern.

Zusammenfassung
---------------

C++ erweitert C um Namespaces, Referenzen, ``constexpr`` und Klassen.
Gezielt eingesetzt, wird Firmware dadurch klarer, ohne Laufzeitkosten
hinzuzufügen.

Siehe auch
----------

- :doc:`c-fundamentals`
- :doc:`object-oriented-programming`
- :doc:`pointers-and-references`
