---
title: ITOA
---

# ITOA

Converts a 32-bit signed integer to a decimal ASCII string.

Syntax:

```netlinx linenums="1"
CHAR[] ITOA (LONG Num)
```

Parameters:

- Num - a 32-bit signed integer to convert to a decimal string.

Result:

- A character string that contains the decimal representation of the specified
  integer.

Example:

```netlinx linenums="1"
STRING = ITOA(501) // STRING = '501'
```

See Also

- [ATOI](ATOI.md)
- [ATOL](ATOL.md)
- [ATOF](ATOF.md)
- [FTOA](FTOA.md)
- [ITOHEX](ITOHEX.md)
- [HEXTOI](HEXTOI.md)
- [CH_TO_WC](Unicode-Keywords/CH_TO_WC.md)
- [WC_TO_CH](Unicode-Keywords/WC_TO_CH.md)
- [RAW_BE](RAW_BE.md)
- [RAW_LE](RAW_LE.md)
- [STRING_TO_VARIABLE](STRING_TO_VARIABLE.md)
- [VARIABLE_TO_STRING](VARIABLE_TO_STRING.md)
- [LENGTH_VARIABLE_TO_STRING](LENGTH_VARIABLE_TO_STRING.md)
- [LENGTH_VARIABLE_TO_XML](LENGTH_VARIABLE_TO_XML.md)
- [XML_TO_VARIABLE](XML_TO_VARIABLE.md)
- [VARIABLE_TO_XML](VARIABLE_TO_XML.md)
- [FORMAT](FORMAT.md)
- [Intrinsic Data Types](../Language-Elements/Data-Types/Intrinsic_Data_Types.md)
