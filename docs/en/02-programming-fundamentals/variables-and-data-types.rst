.. _pf-variables-and-data-types:

Variables and Data Types
========================

.. rubric:: Learning objectives

- Declare and initialize variables.
- Choose a suitable data type and know its size on different MCUs.
- Use fixed-width integers from ``<stdint.h>``.
- Apply ``const``, ``volatile`` and ``static`` correctly.

Overview
--------

A variable is a named memory location with a *type*. The type defines how many
bytes are used, which values can be stored and which operations are allowed.
On microcontrollers with only a few kilobytes of RAM the choice of type
matters.

Concepts
--------

Declaration and initialization
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: c

   int counter;            /* declaration, value undefined if local */
   int speed = 100;        /* declaration with initialization */
   float voltage = 3.3f;   /* f suffix: float literal */
   char letter = 'A';

Basic data types
~~~~~~~~~~~~~~~~

Typical sizes of basic types depend on the target ABI and toolchain:

.. list-table::
   :header-rows: 1

   * - Type
     - AVR (Arduino Uno)
     - 32-bit (ESP32, RP2040)
   * - ``char``
     - 1 byte
     - 1 byte
   * - ``int``
     - 2 bytes
     - 4 bytes
   * - ``long``
     - 4 bytes
     - 4 bytes
   * - ``float``
     - 4 bytes
     - 4 bytes
   * - ``double``
     - 4 bytes
     - 8 bytes

``sizeof(type)`` returns the size in bytes on the current target.

Fixed-width integers
~~~~~~~~~~~~~~~~~~~~

Because ``int`` differs between platforms, embedded code uses the types from
``<stdint.h>``:

.. list-table::
   :header-rows: 1

   * - Type
     - Size
     - Range
   * - ``uint8_t`` / ``int8_t``
     - 8 bit
     - 0 to 255 / -128 to 127
   * - ``uint16_t`` / ``int16_t``
     - 16 bit
     - 0 to 65 535 / -32 768 to 32 767
   * - ``uint32_t`` / ``int32_t``
     - 32 bit
     - 0 to 4 294 967 295 / about +/- 2.1 billion

``bool`` (from ``<stdbool.h>`` in C, built-in in C++) stores ``true`` or
``false``.

Qualifiers
~~~~~~~~~~

``const``
   The value cannot be changed through this name after initialization.
   Whether it is stored in flash or RAM depends on the target and toolchain.

``volatile``
   The value may change outside the normal program flow (hardware register,
   interrupt). It tells the compiler not to omit required reads and writes.
   It does not make an access atomic.

``static``
   Inside a function: the variable keeps its value between calls. At file
   level: the name is visible only inside that file.

Scope and lifetime
~~~~~~~~~~~~~~~~~~

- **Local** variables exist only inside their block and live on the stack.
- **Global** variables exist for the entire program run and are
  zero-initialized.

Examples
--------

.. code-block:: c

   #include <stdint.h>
   #include <stdbool.h>

   const uint8_t LED_PIN = 13;
   volatile bool buttonPressed = false;   /* set in an interrupt */

   uint16_t read_count(void)
   {
       static uint16_t count = 0;         /* keeps its value */
       return ++count;
   }

Common pitfalls
---------------

.. warning::

   **Overflow:** ``uint8_t x = 255; x++;`` results in ``0``. Overflow of a
   *signed* integer is undefined behaviour.

.. warning::

   **Integer division:** ``5 / 2`` is ``2``. Use ``5.0f / 2`` for a
   floating-point result.

.. warning::

   ``volatile`` does not make multi-byte accesses atomic. On an 8-bit MCU,
   protect shared values that an interrupt can change while the main code
   reads them.

.. tip::

   Some small MCUs lack a floating-point unit, so floating-point operations
   may be slow. Consider integer arithmetic (for example millivolts) when
   performance or memory is limited.

Exercises
---------

#. Print ``sizeof`` of all basic types on your board and on your PC.
#. Choose the smallest fixed-width type for a percentage, a temperature in
   tenths of a degree C from -40 to 125 degrees C, and a millisecond timestamp.
#. Explain why a flag shared with an interrupt must be ``volatile``.

Summary
-------

Variables have a type, a scope and a lifetime. Use ``<stdint.h>`` types for
predictable sizes, ``const`` for fixed values and ``volatile`` for data changed
by hardware or interrupts.

See also
--------

- :doc:`operators-and-conditions`
- :doc:`arrays-and-strings`
- :doc:`../03-embedded-systems-fundamentals/memory-and-registers`
