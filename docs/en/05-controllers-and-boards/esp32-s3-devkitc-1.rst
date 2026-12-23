.. _cb-esp32-s3-devkitc-1:

ESP32-S3-DevKitC-1
==================

Overview
--------

The ESP32-S3-DevKitC-1 is a development board built around an ESP32-S3-WROOM
module. Most of the module's GPIO pins are available on two headers, so
peripherals can be connected with jumper wires or a breadboard.

Pinout
------

.. figure:: images/esp32-s3-pinout.jpg
   :alt: Pinout diagram of the ESP32-S3-DevKitC-1
   :target: ../../_images/esp32-s3-pinout.jpg
   :width: 100%

   ESP32-S3-DevKitC-1 pinout. Select the image to open it at full size.

The diagram labels the GPIO pins and their alternate functions, as well as
power and ground connections. A GPIO can support several functions, such as
digital input/output, analog input, touch sensing, or a serial interface. These
functions share pins, so check the pin assignment required by your project.

Pin availability can also depend on the exact module fitted to the board. For
example, GPIO35, GPIO36, and GPIO37 may be used internally for flash or PSRAM
on modules with Octal SPI memory. The ``3V3`` and ``5V`` pins are power rails,
not GPIOs; do not connect a 5 V signal directly to a GPIO.

Setting up the Arduino IDE
--------------------------

To install ESP32 board support through Boards Manager, open the Arduino IDE
preferences and add Espressif's official URL under **Additional Boards
Manager URLs**:

.. code-block:: text

   https://espressif.github.io/arduino-esp32/package_esp32_index.json

Then install the **esp32** package by Espressif Systems in Boards Manager and
select the appropriate ESP32-S3 board under **Tools > Board**. Separate
multiple URLs with commas. For details, see the `Espressif installation guide
<https://docs.espressif.com/projects/arduino-esp32/en/latest/installing.html>`_.

Official documentation
----------------------

For the complete header tables, board revisions, and hardware details, see
`Espressif's ESP32-S3-DevKitC-1 v1.0 guide
<https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitc-1/user_guide_v1.0.html>`_.
