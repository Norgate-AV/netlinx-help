---
title: TIMED_WAIT_UNTIL
---

# TIMED_WAIT_UNTIL

This instruction is used to delay execution of one or more statements until a
particular condition is met.

It is similar to [WAIT_UNTIL](WAIT_UNTIL.md) except that this instruction
provides for a timeout parameter to be specified.

Syntax:

```netlinx linenums="1"
TIMED_WAIT_UNTIL <condition> timeout ['<name>']

{

(* wait statements *)

}
```

See Also

- [Waits](../Language-Elements/Waits/index.md)
- [Timed Waits](../Language-Elements/Waits/Timed_Waits.md)
- [Timed Conditional Waits](../Language-Elements/Waits/Timed_Conditional_Waits.md)
- [WAIT Keywords](../Language-Elements/Waits/WAIT_Keywords.md)
