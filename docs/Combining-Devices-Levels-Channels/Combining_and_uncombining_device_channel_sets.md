---
title: Combining and Uncombining Device/Channel Sets
---

# Combining and Uncombining Device/Channel Sets

Combining [DEVCHAN](../NetLinx-Keywords/DEVCHAN.md) sets is unique to NetLinx. The format for
[COMBINE_CHANNELS](../NetLinx-Keywords/COMBINE_CHANNELS.md) and [UNCOMBINE_CHANNELS](../NetLinx-Keywords/UNCOMBINE_CHANNELS.md) is:

```netlinx linenums="1"
SLONG COMBINE_CHANNELS (<virtual DEVCHAN[]>, <DEVCHAN1[]>, <DEVCHAN2[]>…)
SLONG UNCOMBINE_CHANNELS (<virtual DEVCHAN[]>)
```

To explain the concept of combining [DEVCHAN](../NetLinx-Keywords/DEVCHAN.md) sets, it is necessary to understand how
the [DEVCHAN](../NetLinx-Keywords/DEVCHAN.md) sets are arranged. Rather than the [DEVCHAN](../NetLinx-Keywords/DEVCHAN.md) set being a set
of like functions, such as a set of volume mute buttons across different devices, the
[DEVCHAN](../NetLinx-Keywords/DEVCHAN.md) set should be a group of different functions on the same device, such as 5
lighting presets on an AXU-MSP16. For example:

```netlinx linenums="1"
DEVCHAN dcMSP1 =
{{MSP1,PRESET1},{MSP1,PRESET2},{MSP1,PRESET3},{MSP1,PRESET4},{MSP1,PRESET5}}

DEVCHAN dcMSP2 =
{{MSP2,PRESET1},{MSP2,PRESET2},{MSP2,PRESET3},{MSP2,PRESET4},{MSP2,PRESET5}}

DEVCHAN dcMSP3 =
{{MSP3,PRESET1},{MSP3,PRESET2},{MSP3,PRESET3},{MSP3,PRESET4},{MSP3,PRESET5}}
```

Similar to [COMBINE_DEVICES](../NetLinx-Keywords/COMBINE_DEVICES.md) and [COMBINE_LEVELS](../NetLinx-Keywords/COMBINE_LEVELS.md), the first
[DEVCHAN](../NetLinx-Keywords/DEVCHAN.md) set in a `COMBINE_CHANNEL` function needs to be
referenced to a Virtual Device, as shown below:

```netlinx linenums="1"
DEVCHAN dcVDEV =
{{VDEV,PRESET1},{VDEV,PRESET2},{VDEV,PRESET3},{VDEV,PRESET4},{VDEV,PRESET5}}
```

All of the [DEVCHAN](../NetLinx-Keywords/DEVCHAN.md) sets in the [COMBINE_CHANNELS](../NetLinx-Keywords/COMBINE_CHANNELS.md) function must
have the same number of array elements. The actual [COMBINE_CHANNELS](../NetLinx-Keywords/COMBINE_CHANNELS.md) statement
is:

```netlinx linenums="1"
COMBINE_CHANNELS (dcVDEV, dcMSP1, dcMSP2, dcMSP3)
```

The actual element positions of the [DEVCHAN](../NetLinx-Keywords/DEVCHAN.md) arrays are combined within the program. In
essence, all of the `PRESET1` channels are handled through `[VDEV,PRESET1]` defined as `dcVDEV[1]`.

!!! note

    <!--markdownlint-disable-line-->
    When using `COMBINE_XXXX` and `UNCOMBINE_XXXX` functions dynamically based upon a button event,
    the combining and combining must be done on the release of the button (the active event must be
    complete before a  `COMBINE_XXXX` or `UNCOMBINE_XXXX` function is invoked).

## See Also

-   [Intrinsic Data Types](../Language-Elements/Data-Types/Intrinsic_Data_Types.md)
-   [Conversion Keywords](../NetLinx-Keywords/Conversion_Keywords.md)
