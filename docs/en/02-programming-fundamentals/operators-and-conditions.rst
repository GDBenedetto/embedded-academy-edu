.. _pf-operators-and-conditions:

Operators and Conditions
========================

.. rubric:: Learning objectives

- Use arithmetic, comparison, logical and bitwise operators.
- Set, clear, toggle and test single bits with masks.
- Control program flow with ``if``, ``else``, ``switch`` and ``?:``.

Overview
--------

Operators combine values into expressions. Conditions evaluate expressions to
decide which code runs. In embedded systems, bitwise operators are especially
important because hardware registers are controlled bit by bit.

Concepts
--------

Arithmetic and assignment operators
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1

   * - Operator
     - Meaning
     - Example
   * - ``+ - * /``
     - add, subtract, multiply, divide
     - ``avg = sum / n;``
   * - ``%``
     - remainder (integers only)
     - ``even = (x % 2 == 0);``
   * - ``++ --``
     - increment, decrement
     - ``i++;``
   * - ``+= -= *= /=``
     - compound assignment
     - ``total += value;``

Comparison and logical operators
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Comparisons (``== != < > <= >=``) return ``1`` (true) or ``0`` (false).
Logical operators combine them:

- ``&&`` – AND, ``||`` – OR, ``!`` – NOT.
- Evaluation stops as soon as the result is known (*short-circuit*).

Bitwise operators
~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1

   * - Operator
     - Meaning
   * - ``&``
     - AND
   * - ``|``
     - OR
   * - ``^``
     - XOR
   * - ``~``
     - NOT (invert all bits)
   * - ``<< >>``
     - shift left, shift right

Common bit operations on a register ``reg`` with bit number ``n``:

.. code-block:: c

   reg |=  (1u << n);          /* set bit */
   reg &= ~(1u << n);          /* clear bit */
   reg ^=  (1u << n);          /* toggle bit */
   if (reg & (1u << n)) { }    /* test bit */

Conditions
~~~~~~~~~~

.. code-block:: c

   if (temperature > 30) {
       fan_on();
   } else if (temperature < 25) {
       fan_off();
   } else {
       /* keep current state */
   }

``switch`` selects between integer constants:

.. code-block:: c

   switch (mode) {
   case MODE_IDLE:
       led_off();
       break;
   case MODE_RUN:
       led_on();
       break;
   default:
       error();
       break;
   }

The conditional operator is a short form of ``if``/``else``:

.. code-block:: c

   uint8_t level = (adc > 512) ? HIGH : LOW;

Examples
--------

.. code-block:: cpp
   :caption: Button controls an LED (Arduino)

   constexpr int BUTTON_PIN = 2;
   constexpr int LED_PIN = 13;

   void setup()
   {
       pinMode(BUTTON_PIN, INPUT_PULLUP);
       pinMode(LED_PIN, OUTPUT);
   }

   void loop()
   {
       bool pressed = (digitalRead(BUTTON_PIN) == LOW);
       digitalWrite(LED_PIN, pressed ? HIGH : LOW);
   }

Common pitfalls
---------------

.. warning::

   ``if (x = 5)`` *assigns* 5 and is always true. Use ``==`` for comparison;
   compiler warnings detect this mistake.

.. warning::

   Precedence: ``reg & MASK == 0`` is evaluated as ``reg & (MASK == 0)``.
   Always use parentheses: ``(reg & MASK) == 0``.

.. tip::

   Forgetting ``break`` in a ``switch`` falls through to the next ``case``.
   Mark intended fall-through with a comment.

Exercises
---------

#. Write expressions that set bits 0 and 3 and clear bit 5 of an
   ``uint8_t`` variable.
#. Use ``switch`` to print the name of a weekday from a number 0–6.
#. Rewrite the button example so the LED toggles on each press.

Summary
-------

Arithmetic, comparison and logical operators build expressions; bitwise
operators manipulate individual register bits. ``if``, ``switch`` and ``?:``
choose which code runs. Parentheses avoid precedence errors.

See also
--------

- :doc:`variables-and-data-types`
- :doc:`loops`
- :doc:`../03-embedded-systems-fundamentals/memory-and-registers`
