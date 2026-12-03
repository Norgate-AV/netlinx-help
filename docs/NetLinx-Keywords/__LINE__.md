---
title: __LINE__
---

# \_\_LINE\_\_

At compile time, this keyword is replaced by a constant that contains the line
number the keyword is on.

Example:

```netlinx linenums="1"
SEND_STRING 0,"ITOA(__LINE__)"
```

See Also

- [\_\_DATE\_\_](__DATE__.md)
- [\_\_FILE\_\_](__FILE__.md)
- [\_\_LDATE\_\_](__LDATE__.md)
- [\_\_NAME\_\_](__NAME__.md)
- [\_\_TIME\_\_](__TIME__.md)
- [Compilation Warnings](../Compiler-Warnings-Errors/Compiler-Warnings/Compiler_Warnings.md)
- [Compilation Errors](../Compiler-Warnings-Errors/Compiler-Errors/Compilation_Errors.md)
