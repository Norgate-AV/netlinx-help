---
title: Keywords
---

# Keywords

A keyword defines the operation to perform in a NetLinx command, such as the word [CALL](../NetLinx-Keywords/CALL.md) in
the statement:

```netlinx linenums="1"
CALL 'Read Data' (Buffer)
```

-   Keywords are case _insensitive_.
-   For example, the command [PUSH](../NetLinx-Keywords/PUSH.md) is the same as [push](../NetLinx-Keywords/PUSH.md) and the data type
    [INTEGER](../NetLinx-Keywords/INTEGER.md) is the same as [integer](../NetLinx-Keywords/INTEGER.md).
-   Keywords are reserved, meaning that identifiers (device names, constants or variables) may not
    be defined with the same name.
-   Each keyword reserved by the NetLinx compiler is listed below along with an explanation
    regarding its purpose and usage.

!!! note

    <!-- markdownlint-disable-line -->
    NetLinx specific functions must always be accompanied by parenthesis, even if there are no
    parameters.

## Example

```netlinx linenums="1"
GET_SYSTEM_NUMBER()
```

## See Also

-   [Mainline](Mainline.md)
-   [Statements and Expressions](Statements_and_Expressions.md)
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
