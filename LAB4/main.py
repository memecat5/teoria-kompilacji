import sys
from LAB1.scanner import Scanner
from LAB2.parser import Mparser
from LAB3.TreePrinter import TreePrinter
from LAB4.TypeChecker import TypeChecker

if __name__ == '__main__':

    try:
        filename = sys.argv[1] if len(sys.argv) > 1 else "example.txt"
        file = open(filename, "r")
        text = file.read()
    except IOError:
        print("Cannot open {0} file".format(filename))
        sys.exit(0)

    lexer = Scanner()
    parser = Mparser()
    

    ast = parser.parse(lexer.tokenize(text))

    # Below code shows how to use visitor
    typeChecker = TypeChecker()   
    typeChecker.visit(ast)   # or alternatively ast.accept(typeChecker)
    