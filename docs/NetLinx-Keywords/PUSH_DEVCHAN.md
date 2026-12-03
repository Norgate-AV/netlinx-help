---
title: PUSH_DEVCHAN
---

# PUSH_DEVCHAN

This system variable contains the device-channel (in the way of a
[DEVCHAN](DEVCHAN.md) structure) that was just turned on due to an input change.

Individual fields of this DEVCHAN structure can be accessed using dot-operator
syntax, as shown below:

```netlinx linenums="1"
PUSH_DEVCHAN.Device

PUSH_DEVCHAN.Device.Number

PUSH_DEVCHAN.Device.Port

PUSH_DEVCHAN.Device.System

PUSH_DEVCHAN.Channel
```

- These fields remain valid for one pass through mainline.
- All fields equal to zero is the inactive state of this variable.

See Also

- [DEFINE_LATCHING](Define-Keywords/DEFINE_LATCHING.md)
- [DEFINE_MUTUALLY_EXCLUSIVE](DEFINE_MUTUALLY_EXCLUSIVE.md)
- [DEFINE_TOGGLING](Define-Keywords/DEFINE_TOGGLING.md)
- [ON](ON.md)
- [OFF](OFF.md)
- [TOTAL_OFF](TOTAL_OFF.md)
- [PUSH_CHANNEL](PUSH_CHANNEL.md)
- [RELEASE_CHANNEL](RELEASE_CHANNEL.md)
- [RELEASE_DEVCHAN](RELEASE_DEVCHAN.md)
- [PULSE](PULSE.md)
- [SET_VIRTUAL_CHANNEL_COUNT](Set-Keywords/SET_VIRTUAL_CHANNEL_COUNT.md)
- [COMBINE_CHANNELS](COMBINE_CHANNELS.md)
- [UNCOMBINE_CHANNELS](UNCOMBINE_CHANNELS.md)
- [PUSH & RELEASE Keywords](PUSH_&_RELEASE_Keywords.md)
- [PUSH](PUSH.md)
- [PUSH_CHANNEL](PUSH_CHANNEL.md)
- [PUSH_DEVICE](PUSH_DEVICE.md)
- [RELEASE](RELEASE.md)
- [RELEASE_DEVICE](RELEASE_DEVICE.md)
