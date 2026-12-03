---
title: Event Parameters
---

# Event Parameters

[DEFINE_EVENT](../../NetLinx-Keywords/Define-Keywords/DEFINE_EVENT.md) handlers are stored in an event table providing quick access to code
that must be executed when an event is received.

The event table keeps a list of all events in a sorted order to more quickly determine which code
needs to be accessed for a giving incoming event.  The event table is built before
[DEFINE_START](../../NetLinx-Keywords/Define-Keywords/DEFINE_START.md) runs and it not changed anytime after that.  As a result, there are
certain rules that must be applied to the parameters used in DEFINE_EVENTs.

Since the event table is built before [DEFINE_START](../../NetLinx-Keywords/Define-Keywords/DEFINE_START.md), all event parameters must
contain the correct information prior to [DEFINE_START](../../NetLinx-Keywords/Define-Keywords/DEFINE_START.md).  This requires that all
EVENT parameters must be defined at compile time.  In addition, there are  "shortcuts" to help
fulfill this requirement. Using [BUTTON_EVENT](../../NetLinx-Keywords/BUTTON_EVENT.md) as an example, the simplest version
of event parameters is a device and channel reference.

In the following example, the device, `dvTp`, was defined in the [DEFINE_DEVICE](../../NetLinx-Keywords/Define-Keywords/DEFINE_DEVICE.md)
section, which has the effect of making it an initialized variable of type [DEV](../../NetLinx-Keywords/DEV.md), and the
channel number was a hard-coded value of `1`:

```netlinx linenums="1"
DEFINE_DEVICE
dvTp  = 128:1:0

DEFINE_EVENT
BUTTON_EVENT[dvTp,1]
{
    PUSH:
        SEND_STRING 0,'Button 1 of dvTp was pushed'
}
```

Since both of these value were defined at compile time, the event is entered into the event table
correctly.

In the following example, the event will not perform as the previous one did.  When the code is
compiled, the event parameters are `dvTp`, which is already assigned, and `nMyChannel`, which has a
value of `0`. `nMyChannel` does not get assigned a value of `1` until
[DEFINE_START](../../NetLinx-Keywords/Define-Keywords/DEFINE_START.md), at which time the event has already been added to the event table.

```netlinx linenums="1"
DEFINE_DEVICE
dvTp  = 128:1:0

DEFINE_VARIABLE
Integer nMyChannel

DEFINE_START
nMyChannel = 1

DEFINE_EVENT
BUTTON_EVENT[dvTp,nMyChannel]
{
    PUSH:
        SEND_STRING 0,"'Button ',ITOA(nMyChannel),' of dvTp was pushed'"
}
```

If you were to run this code, you would discover that it did in fact run when button 1 was pushed,
leading us to one of the "shortcuts":

A value of `0` for a Channel or Level Number in a [BUTTON_EVENT](../../NetLinx-Keywords/BUTTON_EVENT.md),
[CHANNEL_EVENT](../../NetLinx-Keywords/CHANNEL_EVENT.md) or [LEVEL_EVENT](../../NetLinx-Keywords/LEVEL_EVENT.md) will be interpreted as an event
handler for all events of that type from the given device number(s).

So, the reason the above example runs when button 1 was pushed is that the above example runs when
any button on `dvTp` is pushed.  This "shortcut" was added so you could define an event handler for
all buttons, channel or levels of a device without having to define a [DEVCHAN](../../NetLinx-Keywords/DEVCHAN.md) of
[DEVLEV](../../NetLinx-Keywords/DEVLEV.md) containing every value you may want to handle.

To make the example 2 behave like the example 1, we simply need to make sure the value of
`nMyChannel` contains a value of `1` at compile time. This is simply done by initializing
`nMyChannel` a value of `1` in the [DEFINE_VARIABLE](../../NetLinx-Keywords/Define-Keywords/DEFINE_VARIABLE.md) section, as shown below:

```netlinx linenums="1"
DEFINE_DEVICE
dvTp  = 128:1:0

DEFINE_VARIABLE
Integer nMyChannel = 1

DEFINE_EVENT
BUTTON_EVENT[dvTp,nMyChannel]
{
    PUSH:
        SEND_STRING 0,"'Button ',ITOA(nMyChannel),' of dvTp was pushed'"
}
```

You may be tempted to use a more traditional variable as the channel number, mainly
[PUSH_CHANNEL](../../NetLinx-Keywords/PUSH_CHANNEL.md) or [RELEASE_CHANNEL](../../NetLinx-Keywords/RELEASE_CHANNEL.md).  It is important to
realize that the identifiers are nothing more than global (system) variable.  At compile time, the
values are defined and contain a value of `0`.

So, the following code will have the effect you expect but probably for a different reason than you
expect.

```netlinx linenums="1"
DEFINE_EVENT
BUTTON_EVENT[dvTp,PUSH_CHANNEL]
{
    PUSH:
        SEND_STRING 0,"'Button ',ITOA(BUTTON.INPUT.CHANNEL),' of dvTp was pushed'"
    RELEASE:
        SEND_STRING 0,"'Button ',ITOA(BUTTON.INPUT.CHANNEL),' of dvTp was released'"
}
```

Although the event will run for both the push and release of all buttons for `dvTp`, you may also be
tempted to think that you need to make sure the event runs for [RELEASE_CHANNEL](../../NetLinx-Keywords/RELEASE_CHANNEL.md)
by adding the following:

```netlinx linenums="1"
DEFINE_EVENT
BUTTON_EVENT[dvTp,PUSH_CHANNEL]
BUTTON_EVENT[dvTp,RELEASE_CHANNEL]
{
    PUSH:
        SEND_STRING 0,"'Button ',ITOA(BUTTON.INPUT.CHANNEL),' of dvTp was pushed'"
    RELEASE:
        SEND_STRING 0,"'Button ',ITOA(BUTTON.INPUT.CHANNEL),' of dvTp was released'"
}
```

However, since both [PUSH_CHANNEL](../../NetLinx-Keywords/PUSH_CHANNEL.md) and [RELEASE_CHANNEL](../../NetLinx-Keywords/RELEASE_CHANNEL.md) have a
value of `0` at compile time, you are in effect stacking two events that are interpreted as running
for any button pushed on the panel and as a result, the event is run twice every time a button is
pushed or released.  This may not seem like a big problem until you try to toggle a variable in the
event: since the event runs twice for every button push, the variable toggles on then toggles off
again.

There are some additional parameter "shortcuts" available.  In all cases, the following rules apply:

-   When a [DEV](../../NetLinx-Keywords/DEV.md) can be used, a [DEV](../../NetLinx-Keywords/DEV.md) array can also be used.
-   When a [DEVCHAN](../../NetLinx-Keywords/DEVCHAN.md) can be used, a [DEVCHAN](../../NetLinx-Keywords/DEVCHAN.md) array can be used.
-   When a [DEVLEV](../../NetLinx-Keywords/DEVLEV.md) can be used, a [DEVLEV](../../NetLinx-Keywords/DEVLEV.md) array can be used.
-   When a [Char](../../NetLinx-Keywords/CHAR.md), [Integer](../../NetLinx-Keywords/INTEGER.md) or [Long](../../NetLinx-Keywords/LONG.md) can be used, a [Char](../../NetLinx-Keywords/CHAR.md),
    [Integer](../../NetLinx-Keywords/INTEGER.md) or [Long](../../NetLinx-Keywords/LONG.md) array can also be used.
-   You can apply more then 1 of the above rules at a time in a given event handler.
-   [GET_LAST](../../NetLinx-Keywords/Get-Keywords/GET_LAST.md) can be used to determine which index of an array (any type) caused the
    event to fire.

The above rules can let you write some interesting event handler. Let's say you wanted to handle 4
buttons from 6 panels all with one button event. You could write:

```netlinx linenums="1"
DEFINE_DEVICE
dvPanel1  = 128:1:0
dvPanel2  = 129:1:0
dvPanel3  = 130:1:0
dvPanel4  = 131:1:0
dvPanel5  = 132:1:0
dvPanel6  = 133:1:0

DEFINE_VARIABLE
DEV dvMyPanels[] = { dvPanel1, dvPanel2, dvPanel3, dvPanel4, dvPanel5, dvPanel6 }
INTEGER nMyButtons[] = { 4, 3, 2, 1 }
INTEGER nPanelIndex
INTEGER nButtonIndex

DEFINE_EVENT
BUTTON_EVENT[dvMyPanels,nMyButtons]
{
    PUSH:
    {
        nPanelIndex = GET_LAST(dvMyPanels)
        nButtonIndex = GET_LAST(nMyButtons)
        SEND_STRING 0,"'Button Index=',ITOA(nButtonIndex),' was pushed on Panel Index=',ITOA(nPanelIndex)"
    }
}
```

This event will be run for all combinations of `dvMyPanel` and `nMyButtons`, 24 buttons in all.

The [GET_LAST](../../NetLinx-Keywords/Get-Keywords/GET_LAST.md) function is very useful when running event using array as parameters.
[GET_LAST](../../NetLinx-Keywords/Get-Keywords/GET_LAST.md) returns an index value, starting at `1`, for the element that triggered the
event.

In the case of `nButtonIndex`, it will contain a value of `1` when button 4 was pressed, a value of
`2` when button 3 was pressed, ... This can be very useful in the case of transmitters and wired
panels where the channel number may not reflect a numerical sequence you would like, such as with
Numeric Keypads.

## See Also

-   [Event Handlers](index.md)
-   [Event Handler Keywords](Event_Handler_Keywords.md)
