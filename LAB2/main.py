import sys
from LAB1.scanner import Scanner
from LAB2.parser import Mparser


if __name__ == '__main__':

    lexer = Scanner()
    parser = Mparser()

    filename = sys.argv[1] if len(sys.argv) > 1 else "LAB2/data/example1.m"
    with open(filename, "r") as file:
        text = file.read()

    parser.parse(lexer.tokenize(text))
