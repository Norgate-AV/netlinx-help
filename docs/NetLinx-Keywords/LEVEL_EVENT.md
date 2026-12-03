---
title: LEVEL_EVENT
---

# LEVEL_EVENT

This keyword defines a level event handler. This type of handler is invoked when
a level change occurs on the specified device-channel.

-  It can only be used in the [DEFINE_EVENT](Define-Keywords/DEFINE_EVENT.md) section of the
  program.
- The level object is available to the level event handler as a local variable.

```netlinx linenums="1"
LEVEL_EVENT[DEVICE,LEVEL] or LEVEL_EVENT[([DEVLEV[])]

{

 // level event handler

}
```

See Also

- [Event Handlers](../Language-Elements/Event-Handlers/index.md)
- [Event Parameters](../Language-Elements/Event-Handlers/Event_Parameters.md)
- [Level Events](../Language-Elements/Event-Handlers/Level_Events.md)
- [Event Handler Keywords](../Language-Elements/Event-Handlers/Event_Handler_Keywords.md)
