.. _pf-loops:

Loops
=====

.. rubric:: Learning objectives

- Use ``for``, ``while`` and ``do``/``while`` loops.
- Control loops with ``break`` and ``continue``.
- Explain the super-loop structure of firmware.
- Replace blocking delays with non-blocking timing.

Overview
--------

Loops repeat code while a condition is true. Firmware itself is usually one
endless loop that reads inputs, processes data and updates outputs.

Concepts
--------

``for`` loop
~~~~~~~~~~~~

Used when the number of iterations is known.

.. code-block:: c

   for (uint8_t i = 0; i < 10; i++) {
       /* runs 10 times, i = 0 ... 9 */
   }

``while`` loop
~~~~~~~~~~~~~~

Checks the condition *before* each iteration.

.. code-block:: c

   while (!sensor_ready()) {
       /* wait */
   }

``do``/``while`` loop
~~~~~~~~~~~~~~~~~~~~~

Checks the condition *after* each iteration, so the body runs at least once.

.. code-block:: c

   do {
       value = read_sensor();
   } while (value == INVALID);

``break`` and ``continue``
~~~~~~~~~~~~~~~~~~~~~~~~~~

- ``break`` leaves the loop immediately.
- ``continue`` skips the rest of the current iteration.

The super-loop
~~~~~~~~~~~~~~

Bare-metal firmware runs forever. In C this is ``for (;;)`` or
``while (1)``; the Arduino framework calls ``loop()`` repeatedly.

.. code-block:: c

   int main(void)
   {
       init_hardware();
       for (;;) {
           read_inputs();
           process();
           write_outputs();
       }
   }

Blocking and non-blocking timing
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``delay()`` stops the whole program. During a delay no button is read and no
data is received. Non-blocking code checks elapsed time instead:

.. code-block:: cpp

   unsigned long last = 0;

   void loop()
   {
       if (millis() - last >= 500) {
           last += 500;
           digitalWrite(LED_PIN, !digitalRead(LED_PIN));
       }
       /* other tasks keep running here */
   }

The subtraction ``millis() - last`` handles timer rollover through unsigned
arithmetic, provided the measured interval is shorter than the timer's full
range.

Examples
--------

.. code-block:: cpp
   :caption: Average of 16 analog readings

   constexpr int SENSOR_PIN = A0;
   constexpr uint8_t SAMPLES = 16;

   uint16_t read_average()
   {
       uint32_t sum = 0;
       for (uint8_t i = 0; i < SAMPLES; i++) {
           sum += analogRead(SENSOR_PIN);
       }
       return sum / SAMPLES;
   }

Common pitfalls
---------------

.. warning::

   ``for (uint8_t i = 0; i < 300; i++)`` never ends: ``uint8_t`` can hold at
   most 255, so ``i < 300`` is always true. Choose a loop variable that can
   hold the limit.

.. warning::

   A ``while`` loop that waits for hardware without a timeout can freeze the
   device if the hardware fails. Add a timeout or a watchdog.

.. tip::

   Off-by-one errors are common: an array with ``N`` elements has indices
   ``0`` to ``N - 1``, so use ``i < N``, not ``i <= N``.

Exercises
---------

#. Print the numbers 1–20 and skip multiples of 3 with ``continue``.
#. Blink two LEDs at 300 ms and 700 ms independently without ``delay()``.
#. Wait for a button press with a 5-second timeout.

Summary
-------

``for``, ``while`` and ``do``/``while`` repeat code; ``break`` and
``continue`` change the flow. Firmware runs in an endless super-loop, and
non-blocking timing with ``millis()`` keeps it responsive.

See also
--------

- :doc:`operators-and-conditions`
- :doc:`functions`
- :doc:`../04-microcontroller-programming/timers-and-counters`
