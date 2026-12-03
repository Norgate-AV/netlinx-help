---
title: Combining and Uncombining Levels
---

# Combining and Uncombining Levels

The NetLinx functions [COMBINE_LEVELS](../NetLinx-Keywords/COMBINE_LEVELS.md) and
[UNCOMBINE_LEVELS](../NetLinx-Keywords/UNCOMBINE_LEVELS.md) are used within events and mainline code to dynamically
change what levels are connected to each other.

It is recommended that a Virtual [DEVLEV](../NetLinx-Keywords/DEVLEV.md) set be used as the first [DEVLEV](../NetLinx-Keywords/DEVLEV.md)
set in the [COMBINE_LEVELS](../NetLinx-Keywords/COMBINE_LEVELS.md) function.

The format for [COMBINE_LEVELS](../NetLinx-Keywords/COMBINE_LEVELS.md) and [UNCOMBINE_LEVELS](../NetLinx-Keywords/UNCOMBINE_LEVELS.md) is:

```netlinx linenums="1"
SLONG COMBINE_LEVELS (<virtual DEVLEV>, <DEVLEV1>, <DEVLEV2> …)
SLONG UNCOMBINE_LEVELS (<virtual DEVLEV>)
```

[DEVLEV](../NetLinx-Keywords/DEVLEV.md) structures defined within the [COMBINE_LEVELS](../NetLinx-Keywords/COMBINE_LEVELS.md) are either
individual [DEVLEV](../NetLinx-Keywords/DEVLEV.md) structures or one dimension of a [DEVLEV](../NetLinx-Keywords/DEVLEV.md) array. Any
reference to the levels is handled through the first device in the list.

The following example code illustrates how to dynamically combine and uncombine levels utilizing
 the [COMBINE_LEVELS](../NetLinx-Keywords/COMBINE_LEVELS.md) and [UNCOMBINE_LEVELS](../NetLinx-Keywords/UNCOMBINE_LEVELS.md) keywords.

```netlinx linenums="1"
DEFINE_DEVICE
VIRTUAL1 = 33000
TP1 = 128
TP2 = 129
TP3 = 130
TP4 = 131

DEFINE_PROGRAM
(*Activate dynamic device combine*)
PUSH[TP4,1]
{
    COMBINE_LEVELS(VIRTUAL1,1,TP1,1,TP2,1,TP3,1)
}

(*Remove dynamic device combine*)
PUSH[TP4,1]
{
    UNCOMBINE_LEVELS(VIRTUAL1,1)
}
```

## See Also

-   [Combining and Uncombining Channels](Combining_and_Uncombining_Channels.md)
-   [Combining and Uncombining Devices](Combining_and_Uncombining_Devices.md)
-   [Combine & Uncombine Keywords](COMBINE_&_UNCOMBINE_Keywords.md)
