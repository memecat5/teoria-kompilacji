from __future__ import print_function
from LAB3 import AST

def addToClass(cls):
    def decorator(func):
        setattr(cls, func.__name__, func)
        return func
    return decorator

class TreePrinter:

    @addToClass(AST.Node)
    def printTree(self, indent=0):
        raise Exception("printTree not defined in class " + self.__class__.__name__)

    # --- TYPY PROSTE ---

    @addToClass(AST.IntNum)
    def printTree(self, indent=0):
        print("|  " * indent + str(self.value))

    @addToClass(AST.FloatNum)
    def printTree(self, indent=0):
        print("|  " * indent + str(self.value))

    @addToClass(AST.String)
    def printTree(self, indent=0):
        print("|  " * indent + self.value)

    @addToClass(AST.Variable)
    def printTree(self, indent=0):
        print("|  " * indent + self.name)

    # --- STRUKTURY DANYCH ---

    @addToClass(AST.Vector)
    def printTree(self, indent=0):
        print("|  " * indent + "VECTOR")
        for elem in self.value:
            # Wektor może zawierać liczby lub wyrażenia
            if isinstance(elem, AST.Node):
                elem.printTree(indent + 1)
            else:
                # Jeśli to np. zwykły float/int nie będący Node (zależy od parsera)
                print("|  " * (indent + 1) + str(elem))

    @addToClass(AST.Matrix)
    def printTree(self, indent=0):
        print("|  " * indent + "MATRIX")
        for vector in self.value:
            vector.printTree(indent + 1)

    @addToClass(AST.Reference)
    def printTree(self, indent=0):
        print("|  " * indent + "REF")
        print("|  " * (indent + 1) + self.name)
        for idx in self.indices:
            idx.printTree(indent + 1)

    # --- OPERACJE ---

    @addToClass(AST.BinExpr)
    def printTree(self, indent=0):
        print("|  " * indent + self.op)
        self.left.printTree(indent + 1)
        self.right.printTree(indent + 1)

    @addToClass(AST.UnaryExpression)
    def printTree(self, indent=0):
        print("|  " * indent + self.op)
        self.operand.printTree(indent + 1)

    @addToClass(AST.Assignment)
    def printTree(self, indent=0):
        print("|  " * indent + self.op)
        self.var.printTree(indent + 1)
        self.expression.printTree(indent + 1)

    @addToClass(AST.MatrixFunction)
    def printTree(self, indent=0):
        print("|  " * indent + self.name)
        self.arg.printTree(indent + 1)

    # --- INSTRUKCJE STERUJĄCE ---

    @addToClass(AST.If)
    def printTree(self, indent=0):
        print("|  " * indent + "IF")
        self.cond.printTree(indent + 1)
        
        print("|  " * indent + "THEN")
        # Obsługa bloku instrukcji (może być listą lub pojedynczym Node)
        if isinstance(self.if_body, list):
            for instr in self.if_body:
                instr.printTree(indent + 1)
        else:
            self.if_body.printTree(indent + 1)

        if self.else_body:
            print("|  " * indent + "ELSE")
            if isinstance(self.else_body, list):
                for instr in self.else_body:
                    instr.printTree(indent + 1)
            else:
                self.else_body.printTree(indent + 1)

    @addToClass(AST.While)
    def printTree(self, indent=0):
        print("|  " * indent + "WHILE")
        self.cond.printTree(indent + 1)
        
        # Obsługa bloku instrukcji
        if isinstance(self.body, list):
            for instr in self.body:
                instr.printTree(indent + 1)
        else:
            self.body.printTree(indent + 1)

    @addToClass(AST.For)
    def printTree(self, indent=0):
        print("|  " * indent + "FOR")
        self.var.printTree(indent + 1)
        
        print("|  " * indent + "RANGE")
        self.start.printTree(indent + 1)
        self.end.printTree(indent + 1)
        
        # Obsługa bloku instrukcji
        if isinstance(self.body, list):
            for instr in self.body:
                instr.printTree(indent + 1)
        else:
            self.body.printTree(indent + 1)

    # --- INNE INSTRUKCJE ---

    @addToClass(AST.Print)
    def printTree(self, indent=0):
        print("|  " * indent + "PRINT")
        for arg in self.args:
            arg.printTree(indent + 1)

    @addToClass(AST.Return)
    def printTree(self, indent=0):
        print("|  " * indent + "RETURN")
        if self.expression:
            self.expression.printTree(indent + 1)

    @addToClass(AST.Break)
    def printTree(self, indent=0):
        print("|  " * indent + "BREAK")

    @addToClass(AST.Continue)
    def printTree(self, indent=0):
        print("|  " * indent + "CONTINUE")

    @addToClass(AST.Error)
    def printTree(self, indent=0):
        # Błędy składniowe zazwyczaj nie trafiają do AST, 
        # ale jeśli masz węzeł Error, warto go wypisać
        print("|  " * indent + "ERROR")