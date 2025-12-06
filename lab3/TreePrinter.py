from __future__ import print_function
from LAB3 import AST

def addToClass(cls):
    def decorator(func):
        setattr(cls, func.__name__, func)
        return func
    return decorator

class TreePrinter:

    tree_branch_symbol = '|'
    space_size = 2
    INDENTATION_STR = tree_branch_symbol + space_size * ' '


    @addToClass(AST.Node)
    def printTree(self, indent=0):
        raise Exception("printTree not defined in class " + self.__class__.__name__)


    @addToClass(AST.IntNum)
    def printTree(self, indent=0):
        print(TreePrinter.INDENTATION_STR * indent + str(self.value))

    @addToClass(AST.FloatNum)
    def printTree(self, indent=0):
        print(TreePrinter.INDENTATION_STR * indent + str(self.value))

    @addToClass(AST.String)
    def printTree(self, indent=0):
        print(TreePrinter.INDENTATION_STR * indent + self.value)

    @addToClass(AST.Variable)
    def printTree(self, indent=0):
        print(TreePrinter.INDENTATION_STR * indent + self.name)


    @addToClass(AST.Vector)
    def printTree(self, indent=0):
        print(TreePrinter.INDENTATION_STR * indent + "VECTOR")
        for elem in self.value:
            elem.printTree(indent + 1)

    # wypisywanie bloków instrukcji dla if, for i while
    @addToClass(AST.Instructions_List)
    def printTree(self, indent=0):
        for instr in self.instructions:
            instr.printTree(indent)

    @addToClass(AST.Matrix)
    def printTree(self, indent=0):
        print(TreePrinter.INDENTATION_STR * indent + "MATRIX")
        for vector in self.value:
            vector.printTree(indent + 1)

    @addToClass(AST.Reference)
    def printTree(self, indent=0):
        print(TreePrinter.INDENTATION_STR * indent + "REF")
        print(TreePrinter.INDENTATION_STR * (indent + 1) + self.name)
        for idx in self.indices:
            idx.printTree(indent + 1)


    @addToClass(AST.BinExpr)
    def printTree(self, indent=0):
        print(TreePrinter.INDENTATION_STR * indent + self.op)
        self.left.printTree(indent + 1)
        self.right.printTree(indent + 1)

    @addToClass(AST.UnaryExpression)
    def printTree(self, indent=0):
        print(TreePrinter.INDENTATION_STR * indent + self.op)
        self.operand.printTree(indent + 1)

    @addToClass(AST.Assignment)
    def printTree(self, indent=0):
        print(TreePrinter.INDENTATION_STR * indent + self.op)
        self.var.printTree(indent + 1)
        self.expression.printTree(indent + 1)

    @addToClass(AST.MatrixFunction)
    def printTree(self, indent=0):
        print(TreePrinter.INDENTATION_STR * indent + self.name)
        self.arg.printTree(indent + 1)


    @addToClass(AST.If)
    def printTree(self, indent=0):
        print(TreePrinter.INDENTATION_STR * indent + "IF")
        self.cond.printTree(indent + 1)
        
        print(TreePrinter.INDENTATION_STR * indent + "THEN")
        self.if_body.printTree(indent + 1)

        if self.else_body:
            print(TreePrinter.INDENTATION_STR * indent + "ELSE")
            self.else_body.printTree(indent + 1)

    @addToClass(AST.While)
    def printTree(self, indent=0):
        print(TreePrinter.INDENTATION_STR * indent + "WHILE")
        self.cond.printTree(indent + 1)
        self.body.printTree(indent + 1)

    @addToClass(AST.For)
    def printTree(self, indent=0):
        print(TreePrinter.INDENTATION_STR * indent + "FOR")
        self.var.printTree(indent + 1)
        
        print(TreePrinter.INDENTATION_STR * (indent + 1) + "RANGE")
        self.start.printTree(indent + 2)
        self.end.printTree(indent + 2)
        self.body.printTree(indent + 1)

    @addToClass(AST.Print)
    def printTree(self, indent=0):
        print(TreePrinter.INDENTATION_STR * indent + "PRINT")
        for arg in self.args:
            arg.printTree(indent + 1)

    @addToClass(AST.Return)
    def printTree(self, indent=0):
        print(TreePrinter.INDENTATION_STR * indent + "RETURN")
        if self.expression:
            self.expression.printTree(indent + 1)

    @addToClass(AST.Break)
    def printTree(self, indent=0):
        print(TreePrinter.INDENTATION_STR * indent + "BREAK")

    @addToClass(AST.Continue)
    def printTree(self, indent=0):
        print(TreePrinter.INDENTATION_STR * indent + "CONTINUE")

    @addToClass(AST.Error)
    def printTree(self, indent=0):
        print(TreePrinter.INDENTATION_STR * indent + "ERROR")

# Do poprawienia z zajęć:
# symbol | jako zmienną statyczną
# dorobić klasę na listę w AST, żeby nie trzeba było korzystać z isinstance