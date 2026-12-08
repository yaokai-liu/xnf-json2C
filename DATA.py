TERMINALS = {
    "TYPE": 0,
    "TACTIC": 0,
    "VARIABLE": 0,
    "UNIVERSE": 0,
    "PARAMETER": 0,
    "IDENTIFIER": 0,
    "VAL_LITERAL": 0,
    "THEOREM_NAME": 0,
    "TYPE_PARAMETER": 0,

    "TERMINATOR": 0
}
KEYWORDS = {
    "EVAL": "#eval",
    "CHECK": "#check",
    "INCLUDE": "#include",

    "INR": "inr",
    "INL": "inl",
    "SUM": "sum",
    "LEFT": "left",
    "REFL": "refl",
    "PROD": "prod",
    "RIGHT": "right",
    "LAMBDA": "lambda",

    "BY": "by",
    "AUTO": "auto",
    "CASE": "case",
    "FROM": "from",
    "WITH": "with",
    "EXACT": "exact",
    "MATCH": "match",
    "MEANS": "means",
    "SINCE": "since",
    "INTRO": "intro",
    "AXIOM": "axiom",
    "DEFINE": "define",
    "THEREIS": "thereis",
    "TYPEDEF": "typedef",
    "THEOREM": "theorem",
    "CONFLICT": "conflict",
    "INDUCTOR": "inductor",
    "RECURSOR": "recursor",
    "INDUCTIVE": "inductive",
    "NAMESPACE": "namespace",
}
SYMBOLS = {
    "AT": "@",
    "PLUS": "+",
    "DOT": ".",
    "NOT": "!",
    "TIMES": "*",
    "TILDE": "~",
    "COMMA": ",",
    "COLON": ":",
    "EQUAL": '=',
    "SEMICOLON": ";",
    "DEF_EQUAL": ':=',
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
TERMINAL_ALIAS = {
    "forall": "PROD",
    "exists": "SUM",
}
TERMINALS.update(KEYWORDS)
TERMINALS.update(SYMBOLS)
