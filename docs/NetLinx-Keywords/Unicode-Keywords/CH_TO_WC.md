---
title: CH_TO_WC
---

# CH_TO_WC

This keyword converts a [CHAR](../CHAR.md) array to a [WIDECHAR](../WIDECHAR.md)
array.

Syntax:

```netlinx
WIDECHAR[] CH_TO_WC(CHAR STRING[])

```

Parameters:

- STRING: a character string to be converted.

Result:

A WIDECHAR array containing the values from the CHAR array.

```netlinx linenums="1"
WIDECHAR wcData[] = CH_TO_WC('ASCII')
```

See Also

- [ATOI](../ATOI.md)

- [ATOL](../ATOL.md)

- [ITOA](../ITOA.md)

- [ATOF](../ATOF.md)

- [FTOA](../FTOA.md)

- [ITOHEX](../ITOHEX.md)

- [HEXTOI](../HEXTOI.md)

- [WC_TO_CH](WC_TO_CH.md)

- [RAW_BE](../RAW_BE.md)

- [RAW_LE](../RAW_LE.md)

- [STRING_TO_VARIABLE](../STRING_TO_VARIABLE.md)

- [VARIABLE_TO_STRING](../VARIABLE_TO_STRING.md)

- [LENGTH_VARIABLE_TO_STRING](../LENGTH_VARIABLE_TO_STRING.md)

- [LENGTH_VARIABLE_TO_XML](../LENGTH_VARIABLE_TO_XML.md)

- [XML_TO_VARIABLE](../XML_TO_VARIABLE.md)

- [VARIABLE_TO_XML](../VARIABLE_TO_XML.md)

- [FORMAT](../FORMAT.md)

- [Intrinsic Data Types](../../Language-Elements/Data-Types/Intrinsic_Data_Types.md)
