---
title: DYNAMIC_APPLICATION_DEVICE()_
---

# DYNAMIC_APPLICATION_DEVICE

Specifies a Duet device that is completely dynamic.  

A dynamically discovered device matching the specified deviceType could be bound
to the duetDevice from anywhere in the system.

Syntax:

```netlinx
DYNAMIC_APPLICATION_DEVICE (DEV duetDevice,  char[] deviceType,  char[] friendlyName)

```

See Also

- [DEVICE Keywords](DEVICE_Keywords.md)

- [Dynamic Device Discovery (DDD)](<../Dynamic-Device-Discovery/Dynamic_Device_Discovery_(DDD).md>)

- [DDD - Static Binding vs. Dynamic Binding](../Dynamic-Device-Discovery/Static-Dynamic-Binding/DDD_-_Static_Binding_vs_Dynamic_Binding.md)

- [Dynamic Binding with DYNAMIC_APPLICATION_DEVICE() and DYNAMIC_POLLED_PORT() APIs](../Dynamic-Device-Discovery/Static-Dynamic-Binding/DDD_-_Dynamic_Binding.md)
