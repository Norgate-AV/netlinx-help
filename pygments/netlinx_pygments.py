"""Pygments syntax highlighting for NetLinx source files."""

import re

from pygments.lexer import RegexLexer, bygroups, include, words
from pygments.token import Comment, Keyword, Name, Number, Operator, Punctuation, String, Text


_IDENTIFIER = r"[A-Za-z_][A-Za-z_0-9]*"
_TYPE = (
    r"(?:CHAR|WIDECHAR|INTEGER|SINTEGER|LONG|SLONG|FLOAT|DOUBLE|"
    r"DEV|DEVCHAN|DEVLEV|VARIANT|VARIANTARRAY)"
)
_SECTION = r"(?:PROGRAM_NAME|MODULE_NAME|DEFINE_[A-Z_]+)"
_END_SECTION = rf"(?=\b{_SECTION}\b)"
_END_HEADER = rf"(?=\{{|;|\b(?:STACK_VAR|LOCAL_VAR|{_SECTION})\b)"


class NetLinxLexer(RegexLexer):
    """Highlight NetLinx syntax without resolving symbols or preprocessing."""

    name = "NetLinx"
    aliases = ["netlinx"]
    filenames = ["*.axs", "*.axi", "*.lib"]
    flags = re.IGNORECASE | re.MULTILINE | re.ASCII

    tokens = {
        "root": [
            (r"\bDEFINE_CONSTANT\b", Keyword.Namespace, "constant-section"),
            (r"\bDEFINE_DEVICE\b", Keyword.Namespace, "device-section"),
            (
                r"\bDEFINE_(?:LIBRARY_)?FUNCTION\b",
                Keyword.Namespace,
                "function-header",
            ),
            (r"\bDEFINE_CALL\b", Keyword.Namespace, "call-header"),
            (r"\bMODULE_NAME\b", Keyword.Namespace, "module-header"),
            (r"\bDEFINE_MODULE\b", Keyword.Namespace, "module-section"),
            (r"\b(?:STRUCT|STRUCTURE)\b", Keyword.Declaration, "structure-header"),
            include("common"),
        ],
        "trivia": [
            (r"[ \t\r\n\u00a0]+", Text.Whitespace),
            (r"//[^\r\n]*", Comment.Single),
            (r"/\*|\(\*", Comment.Multiline, "block-comment"),
            (
                rf"(#(?:define|if_defined|if_not_defined))([ \t]+)({_IDENTIFIER})",
                bygroups(Comment.Preproc, Text.Whitespace, Name.Constant),
            ),
            (r"#(?:define|disable_warning|if_defined|if_not_defined|else|end_if|include|warn)\b", Comment.Preproc),
            (r"<<(?:PPMAIN|PPINC|PPINCI|PPLIB|/PPINC|/PPINCI|/PPLIB)>>", Comment.Preproc),
            (r"\\(?=\r?\n)", Comment.Preproc),
        ],
        "block-comment": [
            (r"/\*|\(\*", Comment.Multiline, "#push"),
            (r"\*/|\*\)", Comment.Multiline, "#pop"),
            (r"[^*/(]+|[*/(]", Comment.Multiline),
        ],
        "single-string": [
            (r"''", String.Escape),
            (r"'", String.Single, "#pop"),
            (r"[^']+", String.Single),
        ],
        "double-literal": [
            (r'""', String.Escape),
            (r'"', String.Double, "#pop"),
            (r'[^"]+', String.Double),
        ],
        "string-expression": [
            (r'"', String.Double, "#pop"),
            include("common"),
        ],
        "keywords": [
            (
                words(
                    (
                        "PROGRAM_NAME", "MODULE_NAME", "DEFINE_DEVICE", "DEFINE_COMBINE",
                        "DEFINE_CONNECT_LEVEL", "DEFINE_MUTUALLY_EXCLUSIVE", "DEFINE_LATCHING",
                        "DEFINE_TOGGLING", "DEFINE_CONSTANT", "DEFINE_TYPE", "DEFINE_VARIABLE",
                        "DEFINE_FUNCTION", "DEFINE_CALL", "DEFINE_START", "DEFINE_MODULE",
                        "DEFINE_EVENT", "DEFINE_PROGRAM", "DEFINE_SYSTEM_VARIABLE",
                        "DEFINE_LIBRARY_FUNCTION",
                    ),
                    suffix=r"\b",
                ),
                Keyword.Namespace,
            ),
            (
                words(
                    ("CONSTANT", "VOLATILE", "NON_VOLATILE", "PERSISTENT", "STACK_VAR", "LOCAL_VAR"),
                    suffix=r"\b",
                ),
                Keyword.Declaration,
            ),
            (
                words(
                    (
                        "IF", "ELSE", "FOR", "WHILE", "LONG_WHILE", "CALL", "SYSTEM_CALL",
                        "RETURN", "BREAK", "CONTINUE", "SWITCH", "CASE", "DEFAULT", "SELECT",
                        "ACTIVE", "WAIT", "WAIT_UNTIL", "TIMED_WAIT_UNTIL", "CANCEL_WAIT",
                        "CANCEL_ALL_WAIT", "CANCEL_WAIT_UNTIL", "CANCEL_ALL_WAIT_UNTIL",
                        "PAUSE_WAIT", "RESTART_WAIT", "PAUSE_ALL_WAIT", "RESTART_ALL_WAIT",
                    ),
                    suffix=r"\b",
                ),
                Keyword,
            ),
            (
                words(
                    (
                        "BUTTON_EVENT", "CHANNEL_EVENT", "DATA_EVENT", "LEVEL_EVENT",
                        "TIMELINE_EVENT", "CUSTOM_EVENT", "ON", "OFF", "PUSH", "RELEASE",
                        "HOLD", "REPEAT", "STANDBY", "AWAKE", "ONLINE", "OFFLINE", "ONERROR",
                        "STRING", "COMMAND", "INCLUDE", "STRUCTURE", "STRUCT", "SEND_STRING",
                        "SEND_COMMAND", "SEND_LEVEL", "TO", "MIN_TO", "CREATE_BUFFER",
                        "CREATE_MULTI_BUFFER", "CLEAR_BUFFER", "CREATE_LEVEL", "COMBINE_DEVICES",
                        "UNCOMBINE_DEVICES", "COMBINE_LEVELS", "UNCOMBINE_LEVELS",
                        "COMBINE_CHANNELS", "UNCOMBINE_CHANNELS", "TRANSLATE_DEVICE",
                        "UNTRANSLATE_DEVICE", "PULSE", "TOTAL_OFF",
                    ),
                    suffix=r"\b",
                ),
                Keyword,
            ),
            (
                words(
                    ("BAND", "BOR", "BXOR", "BNOT", "AND", "OR", "XOR", "NOT", "MOD", "LSHIFT", "RSHIFT"),
                    suffix=r"\b",
                ),
                Operator.Word,
            ),
            (r"(?:TRUE|FALSE)\b", Keyword.Constant),
        ],
        "common": [
            include("trivia"),
            (r"'", String.Single, "single-string"),
            (r'"', String.Double, "string-expression"),
            include("keywords"),
            (
                rf"({_TYPE})([ \t]+)({_IDENTIFIER})\b",
                bygroups(Keyword.Type, Text.Whitespace, Name.Variable),
            ),
            (rf"{_TYPE}\b", Keyword.Type),
            (
                rf"\b({_IDENTIFIER})([ \t]+)({_IDENTIFIER})\b(?=[ \t]*(?:\[|=|,|;|$|//|/\*|\(\*))",
                bygroups(Name.Class, Text.Whitespace, Name.Variable),
            ),
            (r"\$[0-9A-Fa-f]+", Number.Hex),
            (r"(?:[0-9]+\.[0-9]+|\.[0-9]+)(?:e[+-]?[0-9]+)?", Number.Float),
            (r"[0-9]+", Number.Integer),
            (r"\b__(?:FILE|DATE|LDATE|TIME|LINE|NAME)__\b", Name.Builtin),
            (r"\b(?:DATA|BUTTON|LEVEL|CHANNEL|TIMELINE|CUSTOM)\b(?=[ \t]*\.)", Name.Builtin),
            (
                rf"(\.)([ \t]*)({_IDENTIFIER})(?=[ \t\r\n]*\()",
                bygroups(Punctuation, Text.Whitespace, Name.Function),
            ),
            (rf"(\.)([ \t]*)({_IDENTIFIER})", bygroups(Punctuation, Text.Whitespace, Name.Attribute)),
            (rf"{_IDENTIFIER}(?=[ \t\r\n]*\()", Name.Function),
            (rf"{_IDENTIFIER}", Name),
            (r"\+\+|--|==|!=|<>|<=|>=|<<|>>|&&|\|\||\^\^|\.\.|[=+*/%<>!&|^~\-]", Operator),
            (r"[(){}\[\],;:.#\u2026]", Punctuation),
        ],
        "constant-section": [
            (_END_SECTION, Text, "#pop"),
            include("trivia"),
            (r"'", String.Single, "single-string"),
            (r'"', String.Double, "double-literal"),
            include("keywords"),
            (
                rf"\b({_TYPE})([ \t]+)({_IDENTIFIER})\b",
                bygroups(Keyword.Type, Text.Whitespace, Name.Constant),
            ),
            (
                rf"\b({_IDENTIFIER})([ \t]+)({_IDENTIFIER})\b(?=[ \t]*(?:\[|=|,|;|$|//|/\*|\(\*))",
                bygroups(Name.Class, Text.Whitespace, Name.Constant),
            ),
            (rf"\b{_IDENTIFIER}\b(?=[ \t]*(?:\[[^\]\r\n]*\][ \t]*)*=)", Name.Constant),
            include("common"),
        ],
        "device-section": [
            (_END_SECTION, Text, "#pop"),
            include("trivia"),
            (rf"\b{_IDENTIFIER}\b(?=[ \t]*=)", Name.Variable),
            include("common"),
        ],
        "function-header": [
            (r"(?==)", Text, "#pop"),
            (_END_HEADER, Text, "#pop"),
            include("trivia"),
            (r"\(", Punctuation, "parameters"),
            (r"\[", Punctuation, "brackets"),
            (rf"\b{_TYPE}\b", Keyword.Type),
            (
                rf"\b({_IDENTIFIER})([ \t]+)({_IDENTIFIER})\b",
                bygroups(Name.Class, Text.Whitespace, Name.Function),
            ),
            (rf"\b{_IDENTIFIER}\b", Name.Function),
            include("common"),
        ],
        "call-header": [
            (_END_HEADER, Text, "#pop"),
            (r"\(", Punctuation, "parameters"),
            include("common"),
        ],
        "module-header": [
            (_END_SECTION, Text, "#pop"),
            (r"\(", Punctuation, "parameters"),
            include("common"),
        ],
        "module-section": [
            (_END_SECTION, Text, "#pop"),
            include("trivia"),
            (r"'", String.Single, ("module-instance", "single-string")),
            (r'""', String.Double, "module-instance"),
            include("common"),
        ],
        "module-instance": [
            (_END_SECTION, Text, "#pop"),
            include("trivia"),
            (rf"\b{_IDENTIFIER}\b", Name.Variable, "#pop"),
            (r"(?=\S)", Text, "#pop"),
        ],
        "structure-header": [
            (_END_SECTION, Text, "#pop"),
            include("trivia"),
            (rf"\b{_IDENTIFIER}\b", Name.Class, "#pop"),
            (r"(?=\S)", Text, "#pop"),
        ],
        "parameters": [
            include("trivia"),
            (r"\)", Punctuation, "#pop"),
            (r"\[", Punctuation, "brackets"),
            (r"=", Operator, "parameter-initializer"),
            (r"\bCONSTANT\b", Keyword.Declaration),
            (
                rf"\b({_TYPE})([ \t]+)({_IDENTIFIER})\b",
                bygroups(Keyword.Type, Text.Whitespace, Name.Variable),
            ),
            (rf"\b{_TYPE}\b", Keyword.Type),
            (
                rf"\b({_IDENTIFIER})([ \t]+)({_IDENTIFIER})\b",
                bygroups(Name.Class, Text.Whitespace, Name.Variable),
            ),
            (rf"\b{_IDENTIFIER}\b", Name.Variable),
            (r",", Punctuation),
            include("common"),
        ],
        "parameter-initializer": [
            (r"(?=,|\))", Text, "#pop"),
            include("group-openers"),
            include("common"),
        ],
        "group-openers": [
            (r"\(", Punctuation, "parentheses"),
            (r"\[", Punctuation, "brackets"),
            (r"\{", Punctuation, "braces"),
        ],
        "parentheses": [
            (r"\)", Punctuation, "#pop"),
            include("group-openers"),
            include("common"),
        ],
        "brackets": [
            (r"\]", Punctuation, "#pop"),
            include("group-openers"),
            include("common"),
        ],
        "braces": [
            (r"\}", Punctuation, "#pop"),
            include("group-openers"),
            include("common"),
        ],
    }
