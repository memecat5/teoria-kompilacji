import sys
from sly import Lexer


class Scanner(Lexer):

    ignore = ' \t'
    
    ignore_comment = r'\#.*'

    @_(r'\n+')
    def newline(self, t):
        self.lineno += len(t.value)

    tokens = {
        "ID",
        "IF",
        "ELSE",
        "FOR",
        "WHILE",
        "BREAK",
        "CONTINUE",
        "RETURN",
        "EYE",
        "ZEROS",
        "ONES",
        "PRINT",
        "INTNUM",
        "FLOATNUM",
        "DOTADD",
        "DOTSUB",
        "DOTMUL",
        "DOTDIV",
        "GE",
        "LE",
        "EQ",
        "NEQ",
        "ADDASSIGN",
        "SUBASSIGN",
        "MULASSIGN",
        "DIVASSIGN",
        "STRING",
    }

    ID = r'[a-zA-Z_][a-zA-Z0-9_]*'

    ID['if'] = "IF"
    ID['else'] = "ELSE"
    ID['for'] = "FOR"
    ID['while'] = "WHILE"
    ID['break'] = "BREAK"
    ID['continue'] = "CONTINUE"
    ID['return'] = "RETURN"
    ID['eye'] = "EYE"
    ID['zeros'] = "ZEROS"
    ID['ones'] = "ONES"
    ID['print'] = "PRINT"


    DOTADD = r'\.\+'
    DOTSUB = r'\.-'
    DOTMUL = r'\.\*'
    DOTDIV = r'\./'

    GE = r'>='
    LE = r'<='
    EQ = r'=='
    NEQ = r'!='

    ADDASSIGN = r'\+='
    SUBASSIGN = r'-='
    MULASSIGN = r'\*='
    DIVASSIGN = r'/='

    literals = {
        '+', '-', '*', '/', ',', ';', ':', '\'',
        '(', ')', '{', '}', '[', ']', '<', '>', '='
    }


    @_(r'((\d+\.\d*)|(\.\d+))([eE][+-]?\d+)?|(\d+[eE][+-]?\d+)')
    def FLOATNUM(self, t):
        t.value = float(t.value)
        return t
    
    
    @_(r'\d+')
    def INTNUM(self, t):
        t.value = int(t.value)
        return t
    
    
    @_(r'".*?"')
    def STRING(self, t):
        t.value = t.value[1:-1]
        return t

    def error(self, t):
        print(f"Błąd leksykalny w linii {self.lineno}:", t.value)
        return super().error(t)


if __name__ == '__main__':

    lexer = Scanner()

    filename = sys.argv[1] if len(sys.argv) > 1 else "example.txt"
    with open(filename, "r") as file:
        text = file.read()

    for tok in lexer.tokenize(text):
        print(f"{tok.lineno}: {tok.type}({tok.value})")

