---
title: Statements and Expressions
---

# Statements and Expressions

A _statement_ refers to a complete programming instruction such as:

```netlinx linenums="1"
Y = X                 (* Variable Assignment Statement *)
X = X + 1             (* Arithmetic Assignment Statement *)
IF (Y < 10) Y = Y + 1 (* IF Statement *)
[TP, 5] = [VCR, 1]    (* Feedback Statement *)
```

Each of these statements compile, providing the referenced variables are defined.

_Expressions_, on the other hand, are sub-components of statements.

The following expressions are used in the above example:

```netlinx linenums="1"
X + 1                 (* Arithmetic Expression *)
Y < 10                (* Logical Expression *)
Y + 1                 (* Arithmetic Expression *)
[TP, 5]               (* I/O Device Expression *)
[VCR, 1]              (* I/O Device Expression *)
```

Expressions will not compile outside the context of a statement.

!!! note

    <!-- markdownlint-disable-line -->
    It is strongly recommended that each statement appear on a separate line. The compiler cannot
    enforce this since full backward compatibility with the previous Axcess language must be maintained.
    It is also strongly recommended that semicolons be used to terminate each statement (as in the C
    language).

## See Also

-   [Mainline](Mainline.md)
-   [Keywords](Keywords.md)
-   [Devices](Devices.md)
-   [Virtual Devices](Virtual_Devices.md)
-   [Comments](Comments.md)
-   [Identifiers](Identifiers/index.md)
-   [Variables & Constants](Variables-Constants/index.md)
-   [Subroutines](Subroutines-Functions/index.md)
-   [Compiler Directives](Compiler-Directives/index.md)
-   [Arrays](Arrays/index.md)
-   [Assignments](Assignments/index.md)
-   [Intrinsic Data Types](Data-Types/Intrinsic_Data_Types.md)
-   [Event Handlers](Event-Handlers/index.md)
-   [Loops](Loops/index.md)
-   [Strings](Strings/index.md)
-   [Structures](Structures/index.md)
-   [Timeline Functions](Timelines/Timeline_Functions.md)
-   [Waits](Waits/index.md)
