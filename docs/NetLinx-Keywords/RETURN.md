---
title: RETURN
---

# RETURN

This statement is used in a [DEFINE_FUNCTION](Define-Keywords/DEFINE_FUNCTION.md) or
[DEFINE_CALL](Define-Keywords/DEFINE_CALL.md) subroutine to prematurely terminate execution
and/or to return a value to the caller.

Only DEFINE_FUNCTION functions can return values using the [RETURN](RETURN.md)
statement.

Syntax:

```netlinx linenums="1"
RETURN // DEFINE_CALL or function with no return value
```

-or-

```netlinx linenums="1"
RETURN Value // function with return value
```

Upon execution of the RETURN statement, program control is immediately returned
to the caller.

- If the function containing the RETURN statement has a declared return type,
  the parameter Value must be included and must match the specified type.
- If the function has no declared return type, the parameter Value must be
  omitted.

See Also

- [Subroutines](../Language-Elements/Subroutines-Functions/index.md)
- [Subroutines - Calling Parameters](../Language-Elements/Subroutines-Functions/Subroutines_-_Calling_Parameters.md)
- [Subroutines - Return Statements](../Language-Elements/Subroutines-Functions/Subroutines_-_Return_Statements.md)
