---
title: Virtual Devices
---

# Virtual Devices

NetLinx supports the concept of _virtual devices_. A virtual device is a device that does not
physically exist but merely represents one or more devices.

-   Virtual devices carry a device number ranging from `32,768` to `36,863`, a port number of `1`,
    and a system number of `0`.
-   Virtual devices are devices that cannot be taken off the bus.
-   By listing a virtual device as the first device in a [DEFINE_COMBINE](../NetLinx-Keywords/Define-Keywords/DEFINE_COMBINE.md)
    statement or as the first device in a [COMBINE_DEVICES](../NetLinx-Keywords/COMBINE_DEVICES.md),
    [COMBINE_LEVELS](../NetLinx-Keywords/COMBINE_LEVELS.md), or [COMBINE_CHANNELS](../NetLinx-Keywords/COMBINE_CHANNELS.md) statement, the
    abnormalities seen in Axcess `DEFINE_COMBINE` statements are eliminated.

## See Also

-   [Mainline](../Language-Elements/Mainline.md)
-   [Statements and Expressions](../Language-Elements/Statements_and_Expressions.md)
-   [Keywords](../Language-Elements/Keywords.md)
-   [Devices](../Language-Elements/Devices.md)
-   [Comments](../Language-Elements/Comments.md)
-   [Identifiers](../Language-Elements/Identifiers/index.md)
-   [Variables & Constants](../Language-Elements/Variables-Constants/index.md)
-   [Subroutines](../Language-Elements/Subroutines-Functions/index.md)
-   [Compiler Directives](../Language-Elements/Compiler-Directives/index.md)
-   [Arrays](../Language-Elements/Arrays/index.md)
-   [Assignments](../Language-Elements/Assignments/index.md)
-   [Intrinsic Data Types](../Language-Elements/Data-Types/Intrinsic_Data_Types.md)
-   [Event Handlers](../Language-Elements/Event-Handlers/index.md)
-   [Loops](../Language-Elements/Loops/index.md)
-   [Strings](../Language-Elements/Strings/index.md)
-   [Structures](../Language-Elements/Structures/index.md)
-   [Timeline Functions](../Language-Elements/Timelines/Timeline_Functions.md)
-   [Waits](../Language-Elements/Waits/index.md)
