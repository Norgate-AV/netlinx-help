---
title: Data Set Structures
---

# Data Set Structures

NetLinx predefines several structures designed to work with NetLinx device numbers, channels, and
levels. Data sets allow you to group and combine certain elements of NetLinx devices. There are
three data set structures supported by NetLinx:

-   [DEV](../../NetLinx-Keywords/DEV.md) (Device Sets)
-   [DEVCHAN](../../NetLinx-Keywords/DEVCHAN.md) (Device-Channel Sets)
-   [DEVLEV](../../NetLinx-Keywords/DEVLEV.md) (Device-Level Sets)

You have already seen the structure DEV structure in the [DEFINE_DEVICE](../../NetLinx-Keywords/Define-Keywords/DEFINE_DEVICE.md) section.
If we were to define the structure [DEV](../../NetLinx-Keywords/DEV.md) in the [DEFINE_TYPE](../../NetLinx-Keywords/Define-Keywords/DEFINE_TYPE.md) section, it
would look like this:

```netlinx linenums="1"
STRUCTURE DEV
{
    INTEGER DEVICE
    INTEGER PORT
    INTEGER SYSTEM
}
```

The actual instancing of the structure is unique to the [DEV](../../NetLinx-Keywords/DEV.md) structure because you separate
the individual structure's elements with colons (`:`) instead of enclosing the structure with braces
`{}` and separating the elements with commas (`,`). For example:

```netlinx linenums="1"
DEV PANEL_A = 128:1:0  (* correct *)
DEV PANEL_B = {128, 1, 0} (* wrong *)
```

Using the [DEV](../../NetLinx-Keywords/DEV.md) structure, you create the structures [DEVCHAN](../../NetLinx-Keywords/DEVCHAN.md) and
[DEVLEV](../../NetLinx-Keywords/DEVLEV.md) like this:

```netlinx linenums="1"
STRUCTURE DEVCHAN
{
    DEV DEVICE
    INTEGER CHANNEL
}

STRUCTURE DEVLEV
{
    DEV DEVICE
    INTEGER LEVEL
}
```

[DEVCHAN](../../NetLinx-Keywords/DEVCHAN.md) and [DEVLEV](../../NetLinx-Keywords/DEVLEV.md) instance and initialize similarly to other NetLinx
structures:

```netlinx linenums="1"
DEV PANEL_A = 192:1:0
DEV PANEL_B = 129:1:0
DEVCHAN BUTTON_A = { PANEL_A, 1 }
DEVCHAN BUTTON_B = { 128:1:0, 2 }
DEVLEV LEVEL_1 = { PANEL_A, 1 }
DEVLEV LEVEL_2 = { 128:1:0, 2 }
```

[DEV](../../NetLinx-Keywords/DEV.md), [DEVCHAN](../../NetLinx-Keywords/DEVCHAN.md), and [DEVLEV](../../NetLinx-Keywords/DEVLEV.md) are structures built into the NetLinx
language. You can do more with [DEV](../../NetLinx-Keywords/DEV.md), [DEVCHAN](../../NetLinx-Keywords/DEVCHAN.md), and [DEVLEV](../../NetLinx-Keywords/DEVLEV.md) than
you could with structures you create within the code.

```netlinx linenums="1"
DEV PANEL_GROUP1[] = { 128:1:0, 129:1:0, 130:1:0 }
DEV MSP_GROUP[5] = { MSP1, MSP2, MSP3 }
DEVCHAN PRESET1_BUTTONS[5] = { {TP1, 21}, {MSP1, 1}, {134:1:0, 1} }
DEVLEV VOL1_LEVEL[] = { {TP1, 1}, {MSP1, 1}, {192:1:0, 1} }
```

You can use the structures and arrays of the structures within many commands and situations where
you would use a device number, a device and channel combination, or a device and level combination.
These data sets allow you to combine devices, devices and channels, and devices and levels without
using the [DEFINE_COMBINE](../../NetLinx-Keywords/Define-Keywords/DEFINE_COMBINE.md) or [DEFINE_CONNECT_LEVEL](../../NetLinx-Keywords/Define-Keywords/DEFINE_CONNECT_LEVEL.md)
sections. This gives you the ability to combine certain pages of panels or to combine panels under
certain conditions. In Axcess, once the panels were combined you were locked into that system
configuration.

Instead of writing the following statements:

```netlinx linenums="1"
PUSH[MSP1, 1]
PUSH[MSP2, 1]
PUSH[MSP3, 1]
[RELAY, 1] = ![RELAY, 1]
[MSP1, 1] = [RELAY, 1]
[MSP2, 1] = [RELAY, 1]
[MSP3, 1] = [RELAY, 1]
```

You can use device sets or channel sets to accomplish the same functionality:

```netlinx linenums="1"
PUSH[MSP_GROUP,1]  (* MSP_GROUP IS A DEV SET *)
[RELAY, 1] = ![RELAY, 1]
[MSP_GROUP, 1] = [RELAY, 1]
```

or

```netlinx linenums="1"
PUSH[MSP_PRESET1]  (* MSP_PRESET1 IS A DEVCHAN SET *)
[RELAY,1] = ![RELAY, 1]
[MSP_PRESET1] = [RELAY, 1]
```

## See Also

-   [Identifiers](../Identifiers/index.md)
-   [Devices](../Devices.md)
-   [Device Arrays](../Identifiers/Device_Arrays.md)
-   [Device-Channels and Device-Channel Arrays](../Identifiers/Device_Channels_and_Device_Channel_Arrays.md)
-   [Device-Level Arrays](../Identifiers/Device_Level_Arrays.md)
-   [Virtual Devices](../Virtual_Devices.md)
