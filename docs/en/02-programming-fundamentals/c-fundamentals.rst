.. _pf-c-fundamentals:

C Fundamentals
==============

.. rubric:: Learning objectives

- Explain why C is the dominant language for embedded systems.
- Describe the structure of a C source file and a C program.
- Follow the path from source code to a firmware image.
- Write, compile and run a first C program.

Overview
--------

C is a compiled, statically typed, procedural language created in the early
1970s. It gives direct access to memory and hardware while staying portable
between processors. These properties make it the standard language for
microcontroller firmware, operating system kernels and device drivers.

Most vendor SDKs (for example the ESP-IDF or the Raspberry Pi Pico SDK) are
written in C, and Arduino sketches are compiled by a C/C++ compiler.

Concepts
--------

Structure of a C program
~~~~~~~~~~~~~~~~~~~~~~~~

A C program consists of one or more source files (``.c``) and header files
(``.h``). Every hosted program starts at the function ``main``.

.. code-block:: c
   :caption: hello.c

   #include <stdio.h>          /* preprocessor directive: include a header */

   int main(void)              /* program entry point */
   {
       printf("Hello, embedded world!\n");
       return 0;               /* 0 = success */
   }

- ``#include`` copies the content of a header into the file before compilation.
- Statements end with a semicolon ``;``.
- Blocks are enclosed in braces ``{ }``.
- Comments use ``/* ... */`` or ``// ...``.

Source and header files
~~~~~~~~~~~~~~~~~~~~~~~

Headers contain *declarations* (what exists); source files contain
*definitions* (how it works). An include guard prevents a header from being
included twice.

.. code-block:: c
   :caption: led.h

   #ifndef LED_H
   #define LED_H

   void led_init(void);
   void led_toggle(void);

   #endif /* LED_H */

From source code to firmware
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

#. **Preprocessor** – expands ``#include``, ``#define`` and ``#if``.
#. **Compiler** – translates each ``.c`` file into an object file (``.o``).
#. **Linker** – combines object files and libraries into one executable
   (``.elf``) and places code and data at the addresses of the target memory.
#. **Conversion and upload** – the ``.elf`` is usually converted to ``.bin``
   or ``.hex`` and flashed onto the microcontroller.

On a PC the same code is compiled for the host; for a microcontroller a
*cross-compiler* such as ``arm-none-eabi-gcc`` or ``avr-gcc`` is used.

Hosted and freestanding environments
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A PC program runs on an operating system (*hosted*). Firmware often runs
without an operating system (*freestanding*): ``main`` never returns, and
functions such as ``printf`` may be missing or redirected to a serial port.

Examples
--------

Compile and run the first program on a PC:

.. code-block:: console

   $ gcc -Wall -Wextra -std=c11 hello.c -o hello
   $ ./hello
   Hello, embedded world!

A typical bare-metal program never leaves ``main``:

.. code-block:: c

   #include "led.h"

   int main(void)
   {
       led_init();
       for (;;) {
           led_toggle();
           delay_ms(500);     /* delay_ms is provided by the target SDK */
       }
   }

Common pitfalls
---------------

.. warning::

   C does not check array bounds or initialize local variables. Reading an
   uninitialized variable or writing past an array end causes undefined
   behaviour, which on a microcontroller can corrupt other data silently.

.. tip::

   Always compile with warnings enabled (``-Wall -Wextra``) and treat them
   as errors while learning.

Exercises
---------

#. Compile ``hello.c`` and change the message.
#. Split the program into ``main.c``, ``greeting.c`` and ``greeting.h`` and
   compile all files together.
#. Run only the preprocessor (``gcc -E hello.c``) and look at the output.

Summary
-------

C programs are built from source and header files, start in ``main`` and are
translated by preprocessor, compiler and linker into a firmware image. C is
close to the hardware, so the programmer is responsible for memory safety.

See also
--------

- :doc:`cpp-fundamentals`
- :doc:`variables-and-data-types`
- :doc:`../01-development-tools-and-workflow/build-systems`
