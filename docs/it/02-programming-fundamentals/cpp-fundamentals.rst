Fondamenti di C++
=================

.. rubric:: Obiettivi di apprendimento

- Descrivere come C++ estende C.
- Usare namespace, riferimenti, ``constexpr`` e classi semplici.
- Individuare le funzionalità C++ adatte ai microcontrollori.

Panoramica
----------

C++ è nato come «C con classi» e si basa su molte funzionalità di C, ma non
tutti i programmi C validi si compilano senza modifiche come C++. Aggiunge
classi, template e namespace che, se usati con criterio, non richiedono costi
di esecuzione. Arduino, PlatformIO e molte librerie ESP32 usano C++.

Concetti
--------

Differenze rispetto a C
~~~~~~~~~~~~~~~~~~~~~~~

- I file sorgente usano ``.cpp``; gli header spesso ``.h`` o ``.hpp``.
- ``bool``, ``true`` e ``false`` sono parole chiave integrate.
- Le funzioni possono essere sovraccaricate: stesso nome, parametri diversi.
- Il controllo dei tipi è più rigoroso, ad esempio per ``void*``.

Namespace
~~~~~~~~~

I namespace raggruppano i nomi e prevengono conflitti tra librerie.

.. code-block:: cpp

   namespace motor {
       void start();
   }

   motor::start();

Riferimenti
~~~~~~~~~~~

Un riferimento è un alias di una variabile esistente. A differenza di un
puntatore, non può essere nullo né riferirsi in seguito a un altro oggetto.

.. code-block:: cpp

   void increment(int& value)
   {
       value++;
   }

   int counter = 0;
   increment(counter);   // counter ora vale 1

Costanti a tempo di compilazione
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

I valori ``constexpr`` vengono calcolati in fase di compilazione. Sono
un'alternativa tipizzata a ``#define``; la loro collocazione dipende dal
dispositivo e dalla toolchain.

.. code-block:: cpp

   constexpr int LED_PIN = 13;
   constexpr unsigned long BLINK_MS = 500;

Classi
~~~~~~

Una classe raggruppa dati (membri) e funzioni (metodi). Il costruttore
inizializza l'oggetto.

.. code-block:: cpp
   :caption: Classe Led per Arduino

   class Led {
   public:
       explicit Led(int pin) : pin_(pin) {}

       void begin() { pinMode(pin_, OUTPUT); }
       void on()    { digitalWrite(pin_, HIGH); }
       void off()   { digitalWrite(pin_, LOW); }

   private:
       int pin_;
   };

Le classi sono approfondite in :doc:`object-oriented-programming`.

Esempi
------

.. code-block:: cpp
   :caption: Lampeggio con una classe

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

Errori comuni
-------------

.. warning::

   Le eccezioni, RTTI e l'allocazione dinamica frequente (``new``,
   ``std::string``, ``std::vector``) aumentano il codice e possono frammentare
   l'heap limitato di un microcontrollore.

.. tip::

   Per richiamare codice C da C++, dichiararlo dentro ``extern "C" { ... }``
   affinché il linker trovi i nomi dei simboli C.

Esercizi
--------

#. Sostituire un ``#define`` in uno sketch con ``constexpr``.
#. Scrivere e provare una funzione ``swap(int& a, int& b)``.
#. Aggiungere un metodo ``toggle()`` alla classe ``Led``.

Riepilogo
---------

C++ aggiunge namespace, riferimenti, ``constexpr`` e classi a C. Usate con
criterio, queste funzionalità rendono il firmware più chiaro senza costi di
esecuzione.

Vedi anche
----------

- :doc:`c-fundamentals`
- :doc:`object-oriented-programming`
- :doc:`pointers-and-references`
