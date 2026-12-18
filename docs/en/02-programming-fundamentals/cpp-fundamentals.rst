.. _pf-cpp-fundamentals:

C++ Fundamentals
================

.. rubric:: Learning objectives

- Describe how C++ extends C.
- Use namespaces, references, ``constexpr`` and simple classes.
- Decide which C++ features are suitable for microcontrollers.

Overview
--------

C++ started as "C with classes" and builds on many C features, but not every
valid C program compiles unchanged as C++. It adds classes, templates and
namespaces that, when used with care, need not add runtime overhead. Arduino,
PlatformIO projects and many ESP32 libraries use C++.

Concepts
--------

Differences from C
~~~~~~~~~~~~~~~~~~

- Source files use ``.cpp`` (headers ``.h`` or ``.hpp``).
- ``bool``, ``true`` and ``false`` are built-in keywords.
- Functions can be *overloaded* (same name, different parameters).
- Stronger type checking, for example no implicit conversion from ``void*``.

Namespaces
~~~~~~~~~~

Namespaces group names and avoid collisions between libraries.

.. code-block:: cpp

   namespace motor {
       void start();
   }

   motor::start();

References
~~~~~~~~~~

A reference is an alias for an existing variable. Unlike a pointer it cannot
be null and cannot be re-bound.

.. code-block:: cpp

   void increment(int& value)
   {
       value++;
   }

   int counter = 0;
   increment(counter);   // counter is now 1

Compile-time constants
~~~~~~~~~~~~~~~~~~~~~~

``constexpr`` values are computed at compile time. They provide a type-safe
alternative to ``#define``; their storage depends on the target and toolchain.

.. code-block:: cpp

   constexpr int LED_PIN = 13;
   constexpr unsigned long BLINK_MS = 500;

Classes
~~~~~~~

A class bundles data (members) and functions (methods). The constructor
initializes an object.

.. code-block:: cpp
   :caption: Led class for Arduino

   class Led {
   public:
       explicit Led(int pin) : pin_(pin) {}

       void begin() { pinMode(pin_, OUTPUT); }
       void on()    { digitalWrite(pin_, HIGH); }
       void off()   { digitalWrite(pin_, LOW); }

   private:
       int pin_;
   };

Classes are covered in detail in :doc:`object-oriented-programming`.

Examples
--------

.. code-block:: cpp
   :caption: Blink with a class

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

Common pitfalls
---------------

.. warning::

   Features such as exceptions, RTTI and frequent dynamic allocation
   (``new``, ``std::string``, ``std::vector``) increase code size and can
   fragment the small heap of a microcontroller. Many embedded toolchains
   disable exceptions by default.

.. tip::

   To call C code from C++, declare it inside ``extern "C" { ... }`` so the
   linker finds the C symbol names.

Exercises
---------

#. Rewrite a ``#define`` constant from an existing sketch as ``constexpr``.
#. Write a function ``swap(int& a, int& b)`` and test it.
#. Extend the ``Led`` class with a ``toggle()`` method.

Summary
-------

C++ adds namespaces, references, ``constexpr`` and classes to C. Used
selectively, these features make firmware clearer without extra runtime cost.

See also
--------

- :doc:`c-fundamentals`
- :doc:`object-oriented-programming`
- :doc:`pointers-and-references`
