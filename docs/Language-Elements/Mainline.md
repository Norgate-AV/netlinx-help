---
title: Mainline
---

# Mainline

_Mainline_ is the section of the program that is executed continuously by the NetLinx Master
Controller. [DEFINE_PROGRAM](../NetLinx-Keywords/Define-Keywords/DEFINE_PROGRAM.md) contains the code known as _mainline_ that is
executed continuously as long as the Controller has power. Mainline is where all input (button
events, level changes, command/string input, etc.) is processed. After each pass through mainline,
NetLinx services the NetLinx bus and updates its internal structures.

NetLinx runs on multiple threads; mainline and event handlers run on parallel threads. Event
handlers are defined within NetLinx and operate like mini-mainlines. They contain far less code and
run faster than mainline. If an event occurs, and an event handler has been defined for that event,
NetLinx bypasses mainline and runs the event handler.

A typical NetLinx program is composed of a number of different sections. Each section defines some
aspect of a program such as device definitions, variable declarations, channel characteristics or
event processing. The sections that can comprise a NetLinx program are listed below:

|                                                 |                                                           |
| ----------------------------------------------- | --------------------------------------------------------- |
| [DEFINE_DEVICE](../NetLinx-Keywords/Define-Keywords/DEFINE_DEVICE.md)               | [DEFINE_MUTUALLY_EXCLUSIVE](../NetLinx-Keywords/DEFINE_MUTUALLY_EXCLUSIVE.md) |
| [DEFINE_COMBINE](../NetLinx-Keywords/Define-Keywords/DEFINE_COMBINE.md)             | [DEFINE_TOGGLING](../NetLinx-Keywords/Define-Keywords/DEFINE_TOGGLING.md)                     |
| [DEFINE_CONSTANT](../NetLinx-Keywords/Define-Keywords/DEFINE_CONSTANT.md)           | [DEFINE_CALL](../NetLinx-Keywords/Define-Keywords/DEFINE_CALL.md)                             |
| [DEFINE_TYPE](../NetLinx-Keywords/Define-Keywords/DEFINE_TYPE.md)                   | [DEFINE_FUNCTION](../NetLinx-Keywords/Define-Keywords/DEFINE_FUNCTION.md)                     |
| [DEFINE_VARIABLE](../NetLinx-Keywords/Define-Keywords/DEFINE_VARIABLE.md)           | [DEFINE_START](../NetLinx-Keywords/Define-Keywords/DEFINE_START.md)                           |
| [DEFINE_CONNECT_LEVEL](../NetLinx-Keywords/Define-Keywords/DEFINE_CONNECT_LEVEL.md) | [DEFINE_EVENT](../NetLinx-Keywords/Define-Keywords/DEFINE_EVENT.md)                           |
| [DEFINE_LATCHING](../NetLinx-Keywords/Define-Keywords/DEFINE_LATCHING.md)           | [DEFINE_PROGRAM](../NetLinx-Keywords/Define-Keywords/DEFINE_PROGRAM.md)                       |

Not all of the sections listed above are required to create a complete program. Only
[DEFINE_PROGRAM](../NetLinx-Keywords/Define-Keywords/DEFINE_PROGRAM.md) or [DEFINE_EVENT](../NetLinx-Keywords/Define-Keywords/DEFINE_EVENT.md) is required. Other sections
are required only to support code in one of these two sections, although the compiler might require
more.

The event processing is managed through code in the [DEFINE_EVENT](../NetLinx-Keywords/Define-Keywords/DEFINE_EVENT.md) section. This
provides an efficient mechanism for processing events, in that mainline does not have to be
traversed to process a single I/O request. A handler can be defined for processing device-specific
events as well as providing feedback for the device initiating the event notification. If a handler
is present, mainline will not be called to process the event; the handler is called instead. Once
the handler completes its execution, the system is ready to process the next input message. When no
more messages are pending, mainline is run. In effect, mainline becomes an _idle time_ process.

!!! note

    <!-- markdownlint-disable-line -->
    Even if you do not include any code in mainline (the [DEFINE_PROGRAM](../NetLinx-Keywords/Define-Keywords/DEFINE_PROGRAM.md) section), feedback statements from button event handlers are still run as part of mainline.

The illustration below illustrates message and mainline processing as it appears in the NetLinx
system. Note that bus servicing is taken care of by a separate process thread (_Connection Manager &
Message Dispatcher_) and therefore is not a task that must follow mainline as in an Axcess system.

![Message_and_Mainline_processing](../assets/img/Message_and_Mainline_processing.gif "Message_and_Mainline_processing.gif")

## See Also

-   [Statements and Expressions](Statements_and_Expressions.md)
-   [Keywords](Keywords.md)
-   [Devices](Devices.md)
-   [Virtual Devices](Virtual_Devices.md)
-   [Comments](Comments.md)
-   [Identifiers](Identifiers/index.md)
-   [Variables & Constants](Variables-Constants/index.md)
-   [Subroutines](Subroutines-Functions/index.md)
-   [Compiler Directives](Compiler-Directives/index.md)
-   [Arrays](Arrays/index.md)
-   [Assignments](Assignments/index.md)
-   [Intrinsic Data Types](Data-Types/Intrinsic_Data_Types.md)
-   [Event Handlers](Event-Handlers/index.md)
-   [Loops](Loops/index.md)
-   [Strings](Strings/index.md)
-   [Structures](Structures/index.md)
-   [Timeline Functions](Timelines/Timeline_Functions.md)
-   [Waits](Waits/index.md)
