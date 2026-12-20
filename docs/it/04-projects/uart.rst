.. _projects-uart:

UART
====

.. code-block:: text

   src/
   ├── sender/
   │   └── sender.ino
   └── receiver/
       └── receiver.ino

Il trasmettitore legge tre pulsanti (pin 2, 3 e 4) e due potenziometri
(``A0`` e ``A1``). Invia i cinque valori in quest'ordine come riga CSV a
9600 baud, ad esempio ``1,0,1,512,768``. Il ricevitore stampa i valori una
sola volta per ogni riga valida.

Collega il pin TX del trasmettitore al pin RX del ricevitore. Le schede
devono avere una massa comune (GND) e livelli logici compatibili.

``src/sender/sender.ino``
-------------------------

.. container:: uart-source

   .. literalinclude:: ../../../projects/uart/src/sender/sender.ino
      :language: cpp

``src/receiver/receiver.ino``
-----------------------------

.. container:: uart-source

   .. literalinclude:: ../../../projects/uart/src/receiver/receiver.ino
      :language: cpp
