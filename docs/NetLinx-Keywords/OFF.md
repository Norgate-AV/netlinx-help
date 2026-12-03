---
title: OFF
---

# OFF

This keyword is used to turn a channel or variable off.

If used with a variable, OFF sets it to zero.

Syntax:

```netlinx linenums="1"
OFF[DEVICE,CHANNEL]

OFF[DEVCHAN[]]

OFF[Variable]
```

Parameters:

- DEVICE refers to:

DEVICE – a single device number constant.

D:P:S – a constant device specification such as TP:1:0.

DEV[] – a device array.

- CHANNEL refers to:

Channel – a single channel number.

CHAN[] – a channel array.

- DEVCHAN[] refers to a device-channel array.
- Variable refers to a variable defined under the
  [DEFINE_VARIABLE](Define-Keywords/DEFINE_VARIABLE.md) section.

See Also

- [DEFINE_LATCHING](Define-Keywords/DEFINE_LATCHING.md)
- [DEFINE_MUTUALLY_EXCLUSIVE](DEFINE_MUTUALLY_EXCLUSIVE.md)
- [DEFINE_TOGGLING](Define-Keywords/DEFINE_TOGGLING.md)
- [ON](ON.md)
- [TOTAL_OFF](TOTAL_OFF.md)
- [PUSH_CHANNEL](PUSH_CHANNEL.md)
- [RELEASE_CHANNEL](RELEASE_CHANNEL.md)
- [PUSH_DEVCHAN](PUSH_DEVCHAN.md)
- [RELEASE_DEVCHAN](RELEASE_DEVCHAN.md)
- [PULSE](PULSE.md)
- [SET_VIRTUAL_CHANNEL_COUNT](Set-Keywords/SET_VIRTUAL_CHANNEL_COUNT.md)
- [COMBINE_CHANNELS](COMBINE_CHANNELS.md)
- [UNCOMBINE_CHANNELS](UNCOMBINE_CHANNELS.md)
