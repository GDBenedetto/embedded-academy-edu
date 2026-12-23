.. _wc-csv-control-messages:

Control with CSV Messages
=========================

.. rubric:: Learning objectives

- Distinguish CSV as a data format from wireless transmission.
- Explain a simple message format for drive and steering values.
- Identify the limitations and safety measures of this control method.

Overview
--------

A remote controller can send steering values as text to a toy car. The car
receives the message, parses the values, and controls the motor and steering.
One way to represent several values is CSV (*Comma-Separated Values*): values
are separated by commas.

CSV defines the data representation, not the radio transmission. Sender and
receiver therefore need a suitable link, for example 433-MHz radio modules,
as well as an agreed message format and value meanings.

Concepts
--------

Transmit control values
~~~~~~~~~~~~~~~~~~~~~~~

The controller can read a joystick position and convert it into drive and
steering values. It combines these values into a message and sends it over the
radio link. The receiver parses the message, validates it, and applies only
valid values.

Both sides must agree on:

- Field order and meaning.
- Allowed ranges and the meaning of signs and zero.
- How a complete message is recognized, for example by a line ending or packet
  boundary.
- Transmission frequency and behavior when messages are invalid or missing.

Message endings
~~~~~~~~~~~~~~~

In a continuous data stream, messages can follow one another. Sender and
receiver can agree that every message ends with a line feed (**LF**, ``0x0A``),
normally written ``\n``. Thus ``60,-20\n`` represents the text values followed
by the LF character; ``\n`` is not transmitted as two literal text characters.

Another convention is a carriage return (**CR**, ``0x0D``) followed by LF.
This sequence is called **CRLF** and is normally written ``\r\n``. Both sides
must agree on one format. NMEA 0183 uses CRLF.

If the radio library already supplies complete packets, one message per packet
may be used and no extra line ending is required.

NMEA 0183 in addition to CSV
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

NMEA 0183 is an independent communication specification for devices such as
GNSS receivers and navigation equipment. Its text messages also contain
comma-separated fields, but use additional structure and content rules. It is
neither a CSV radio standard nor the control format used in the following
example.

Example
-------

For a simple control format using LF as the message ending:

.. code-block:: text

   60,-20\n

Here ``\n`` represents the final LF character. If both sides use CRLF, the
representation is ``60,-20\r\n``. The ``\n`` and ``\r\n`` forms make control
characters visible; they must not be transmitted as literal text.

The first field represents drive and the second steering. Both are integers
from -100 to 100. For drive, a positive value means forward, a negative value
means reverse, and 0 means stop. For steering, a negative value means left,
a positive value means right, and 0 means straight.

The example therefore requests forward motion at drive value 60 and left
steering at value -20. This mapping is illustrative; the numbers do not imply
a specific speed or steering angle.

This format allows exactly two integer fields. General CSV can contain quoted
fields with commas or line breaks, neither of which is provided for in this
simple control format.

Common pitfalls
---------------

- **Confusing CSV with radio:** commas do not define transmission boundaries,
  acknowledge reception, or detect corrupted packets.
- **Using unchecked values:** validate the field count, numeric format, and
  ranges and stop the motor when a message is invalid.
- **Assuming messages are unlimited:** set a maximum message length. Reject
  excessively long messages and incomplete messages.
- **Ignoring link loss:** stop the motor if no valid message arrives within a
  fixed timeout.
- **Assuming protection:** CSV provides neither error detection nor protection
  against unauthorized commands. Additional measures are required.

Summary
-------

CSV can represent control values as comma-separated text. The radio link,
message structure, and behavior after errors must be defined separately.

See also
--------

- :doc:`433-mhz-rf-transmitter-and-receiver`
- `Comma-separated values <https://en.wikipedia.org/wiki/Comma-separated_values>`__
- `NMEA 0183 <https://en.wikipedia.org/wiki/NMEA_0183>`__
