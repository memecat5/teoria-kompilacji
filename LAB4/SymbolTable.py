

class Type:
    def __str__(self):
        return self.__class__.__name__

class IntType(Type):
    def __eq__(self, other):
        return isinstance(other, IntType)

class FloatType(Type):
    def __eq__(self, other):
        return isinstance(other, FloatType)

class StringType(Type):
    def __eq__(self, other):
        return isinstance(other, StringType)


class VectorType(Type):
    def __init__(self, size, elem_type=None):
        self.size = size         # np. 5
        self.elem_type = elem_type # np. IntType()

    def __str__(self):
        return f"Vector({self.size})"

    def __eq__(self, other):
        return isinstance(other, VectorType)

class MatrixType(Type):
    def __init__(self, rows, cols, elem_type=None):
        self.rows = rows
        self.cols = cols
        self.elem_type = elem_type

    @property
    def size(self):
        return (self.rows, self.cols)

    def __str__(self):
        return f"Matrix({self.rows}x{self.cols})"

    def __eq__(self, other):
        return isinstance(other, MatrixType)
    

class VariableSymbol():
    def __init__(self, name, type: Type):
        self.name = name
        self.type = type


class SymbolTable(object):

    def __init__(self, parent, name): # parent scope and symbol table name
        self.parent = parent
        self.name = name
        self.symbols = {}   # słownik symboli

    def put(self, name, symbol): # put variable symbol or fundef under <name> entry
        self.symbols[name] = symbol
        # czy trzeba sprawdzać czy już istnieje?
        # wydaje mi się że nie, bo to tylko zmienne, które mogą być redefiniowane

    def get(self, name): # get variable symbol or fundef from <name> entry
        if name in self.symbols:
            return self.symbols[name]
        elif self.parent is not None:
            return self.parent.get(name)
        else:
            return None

    def getParentScope(self):
        return self.parent

    def pushScope(self, name):
        return SymbolTable(self, name)
    # tworzymy i zwracamy dziecko obecnego zakresu

    def popScope(self):
        return self.parent
    # zwracamy rodzica obecnego zakresu


