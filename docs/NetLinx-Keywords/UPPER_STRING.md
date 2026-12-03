---
title: UPPER_STRING
---

# UPPER_STRING

Changes all alphabetic characters in the specified string to upper case. The
syntax:

```netlinx linenums="1"
CHAR[] UPPER_STRING (CHAR STRING[])

WIDECHAR[] UPPER_STRING (WIDECHAR STRING[])
```

Parameters:

- STRING - the character string to convert to upper case.

Result:

- The converted character string.

Example:

```netlinx linenums="1"
UCString = UPPER_STRING(STRING)
```

See Also

- [LOWER_STRING](LOWER_STRING.md)
