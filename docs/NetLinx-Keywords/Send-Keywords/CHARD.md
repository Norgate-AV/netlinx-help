---
title: CHARD
---

# CHARD

Sets the delay between all transmitted characters to that specified in
100-microsecond increments.

A microsecond (mU) represents one one-millionth of a second.

Syntax:

```netlinx
CHARD-<time in 100 microsecond increments>

```

Example:

```netlinx
SEND_COMMAND device,'CHARD-100'

```

Sets a 10 mS delay between all transmitted characters.

See Also

- [CHARDM](CHARDM.md)

- [Send Keywords](Send_Keywords.md)
