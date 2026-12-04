TERMINALS = {
    "TYPE": 0,
    "VARIABLE": 0,
    "UNIVERSE": 0,
    "IDENTIFIER": 0,
    "VAL_LITERAL": 0,

    "TERMINATOR": 0
}
KEYWORDS = {
    "EVAL": "eval",
    "CHECK": "check",
    "INCLUDE": "include",
    "SUM": "sum",
    "PROD": "prod",
    "LAMBDA": "lambda",

    "DEFINE": "define",
    "TYPEDEF": "typedef",
}
SYMBOLS = {
    "AT": "@",
    "OR": "+",
    "DOT": ".",
    "NOT": "!",
    "AND": "*",
    "REFL": "&",
    "TILDE": "~",
    "COMMA": ",",
    "COLON": ":",
    "EQUAL": '=',
    "SEMICOLON": ";",
    "LEFT_ARROW": "<-",
    "RIGHT_ARROW": "->",
    "DOUBLE_COLON": "::",
    "DOUBLE_EQUAL": '==',
    "QUESTION_MARK": "?",
    "LEFT_PARENTHESIS": "(",
    "RIGHT_PARENTHESIS": ")",
    "LEFT_ANGLE_BRACKET": "<",
    "RIGHT_ANGLE_BRACKET": ">",
    "LEFT_CURLY_BRACKET": "{",
    "RIGHT_CURLY_BRACKET": "}",
    "LEFT_SQUARE_BRACKET": "[",
    "RIGHT_SQUARE_BRACKET": "]",
}
BUILTINS = {

}
TARGET_ALIASES = {

}

TERMINALS.update(KEYWORDS)
TERMINALS.update(SYMBOLS)
