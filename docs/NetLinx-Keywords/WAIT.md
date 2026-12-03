---
title: WAIT
---

# WAIT

This keyword is used to delay execution of one or more statements for a
specified period of time.

Syntax:

```netlinx linenums="1"
WAIT time ['<name>']

{

 (* wait statements *)

}
```

The NetLinx interpreter accepts any type of number (including Floats and
Doubles) for WAIT times but it casts them to an unsigned 32-bit number, i.e. a
long.

So the max wait time 2^32 or 4294967295 100th's of a second.

Example:

```netlinx linenums="1"
WAIT 42949672l9.5 // wait ~1.36 years

{

// do something a long time from now

}
```

See Also

- [WAITs](../Language-Elements/Waits/index.md)
- [WAIT Keywords](../Language-Elements/Waits/WAIT_Keywords.md)
