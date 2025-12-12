from LAB3 import AST
from LAB4.SymbolTable import SymbolTable, VariableSymbol, Type, IntType, FloatType, StringType, VectorType, MatrixType


class NodeVisitor(object):

    def visit(self, node):
        method = 'visit_' + node.__class__.__name__
        visitor = getattr(self, method, self.generic_visit)
        return visitor(node)


    def generic_visit(self, node):
        if isinstance(node, list):
            for elem in node:
                self.visit(elem)
            return

        if isinstance(node, AST.Node):
            for field, value in vars(node).items():
                if isinstance(value, list):
                    for item in value:
                        if isinstance(item, AST.Node):
                            self.visit(item)
                elif isinstance(value, AST.Node):
                    self.visit(value)



class TypeChecker(NodeVisitor):
    def __init__(self):
        self.table = SymbolTable(None, 'global')
        self.loop_nesting = 0   # zagnieżdżenie pętli

    def print_error(self, node: AST.Node, msg):
        print(f"Line {node.lineno}: {msg}")

    def visit_BinExpr(self, node):
                                          # alternative usage,
                                          # requires definition of accept method in class Node
        type1 = self.visit(node.left)     # type1 = node.left.accept(self) 
        type2 = self.visit(node.right)    # type2 = node.right.accept(self)
        op    = node.op

        if type1 is None or type2 is None:
            return None
        
        if isinstance(type1, MatrixType) and isinstance(type2, MatrixType):
            if op in ['+', '-', '.+', '.-', '.*', './']:
                if type1.size != type2.size:
                    self.print_error(node, f"Matrix size mismatch: {type1.size} vs {type2.size}")
                    return None
                return MatrixType(type1.rows, type1.cols, type1.elem_type)

            elif op == '*':
                if type1.cols != type2.rows:
                    self.print_error(node, f"Matrix size mismatch for multiplication:  {type1.size} vs {type2.size}")
                    return None
                else:
                    return MatrixType(type1.rows, type2.cols, type1.elem_type)
            
        if isinstance(type1, VectorType) and isinstance(type2, VectorType):
            if op in ['+', '-', '.+', '.-', '.*', './']:    # w sumie nie wiem co z mnożeniem i dzieleniem
                if type1.size != type2.size:
                    self.print_error(node, f"Vector lengths mismatch: {type1} vs {type2}")
                    return None
                return type1

        # operacje na liczbach
        if isinstance(type1, (IntType, FloatType)) and isinstance(type2, (IntType, FloatType)):
            if op in ['<', '>', '<=', '>=', '==', '!=']: # porównania - wychodzi 0 lub 1 (int)
                return IntType()
            
            # jak jeden jest float, to wszystko castujemy na floaty
            if isinstance(type1, FloatType) or isinstance(type2, FloatType) or op == '/':
                return FloatType()
            return IntType()
        
        # konkatenacja stringów
        if isinstance(type1, StringType) and op == '+' and isinstance(type2, StringType):
            return StringType()
        
        # mnożenie stringa przez int, jak w pythonie
        if isinstance(type1, StringType) and op == '*' and isinstance(type2, IntType):
            return StringType()
            
        self.print_error(node, f"Unsupported operation {op} on {type1} and {type2} ")

 
    def visit_IntNum(self, node):
        return IntType()
    def visit_FloatNum(self, node):
        return FloatType()
    def visit_String(self, node):
        return StringType()

    def visit_Variable(self, node):
        symbol = self.table.get(node.name)
        if symbol is None:
            self.print_error(node, f"Using undefined variable {node.name}")
        
        return symbol.type
        
    def visit_Assignment(self, node):
        expr_type = self.visit(node.expression)

        if expr_type is None:
            return None
    
        op = node.op
    
        if op == '=':
            self.table.put(node.var.name, VariableSymbol(node.var.name, expr_type))
        
        else:   # tutaj zmienna musi już instnieć
            var_symbol: VariableSymbol = self.table.get(node.var.name)
            if var_symbol is None:
                self.print_error(node, f"Using undefined variable {node.var.name}")

            elif var_symbol.type != expr_type:  # można tak, bo jest override dla __eq__
                self.print_error(node, f"Mismached types: assigning {expr_type} to {var_symbol.type}")

            else:
                return expr_type    # chyba?
            
    
    def visit_Vector(self, node):
        if not node.value:
            self.print_error(node, f"Empty vector is not allowed")
            return None
        
        elem_type = self.visit(node.value[0])

        if elem_type is None:
            return None

        for elem in node.value[1:]:
            t = self.visit(elem)
            if t is None:
                return None
            elif type(elem_type) != type(t):
                self.print_error(node, f"Vector elements must have the same type")
                return None
            
        return VectorType(len(node.value), elem_type)
    

    def visit_Matrix(self, node):
        if not node.value:
            self.print_error("Empty matrix is not allowed")
            return None
        
        # wartości tu to listy wektorów
        vec_type = self.visit(node.value[0])
        if vec_type is None:
            return None
        elif not isinstance(vec_type, VectorType):
            self.print_error(node, "Matrix rows must be vectors")
        
        cols = vec_type.size

        for elem in node.value[1:]:
            t = self.visit(elem)
            if t is None:
                return None
            elif not isinstance(t, VectorType):
                self.print_error(node, "Matrix rows must be vectors")
                return None
            elif t.size != cols:
                self.print_error(node, "All rows must be the same size")
                return None
            elif type(t.elem_type) != type(vec_type.elem_type):
                self.print_error(node, "All matrix elements must be the same type")
                return None

        
        return MatrixType(len(node.value), cols, vec_type.elem_type)

    def visit_MatrixFunction(self, node):
        arg_type = self.visit(node.arg)

        if arg_type is None:
            return None
        elif not isinstance(arg_type, IntType):
            self.print_error(f"Function {node.name} argument must be a positive integer")
            return None
        
        size = getattr(node.arg, "value", None)
        if size is not None and size < 1:
            self.print_error(f"Function {node.name} argument must be a positive integer")
            return None
        
        return MatrixType(size, size, IntType())


    def visit_Reference(self, node):
        symbol = self.table.get(node.name)
        if not symbol:
            self.print_error(node, f"Undefined variable '{node.name}'")
            return None

        var_type = symbol.type
        
        # 1. Sprawdzenie czy zmienna jest kolekcją
        if not isinstance(var_type, (MatrixType, VectorType)):
            self.print_error(node, f"Variable '{node.name}' is not indexable")
            return None

        # 2. Sprawdzenie liczby indeksów
        dims = len(node.indices)
        if isinstance(var_type, VectorType) and dims != 1:
             self.print_error(node, f"Vector expects 1 index, got {dims}")
             return None
        if isinstance(var_type, MatrixType) and dims != 2:
             self.print_error(node, f"Matrix expects 2 indices, got {dims}")
             return None

        # 3. Sprawdzenie typów indeksów i zakresów
        for i, idx in enumerate(node.indices):
            idx_type = self.visit(idx)
            if not isinstance(idx_type, IntType):
                self.print_error(node, "Indices must be integers")
                return None
            
            # Jeśli indeks jest stałą (IntNum), sprawdzamy zakres
            if isinstance(idx, AST.IntNum):
                val = idx.value
                limit = None
                
                if isinstance(var_type, VectorType):
                    limit = var_type.size
                elif isinstance(var_type, MatrixType):
                    limit = var_type.rows if i == 0 else var_type.cols
                
                # Uwaga: Jeśli limit jest None (bo macierz z funkcji bez stałej), pomijamy sprawdzenie
                if limit is not None:
                     if val < 0 or val >= limit:
                         self.print_error(node, f"Index {val} out of bounds (0-{limit-1})")
                         return None

        return var_type.elem_type

    def visit_If(self, node):
        self.visit(node.cond)
        self.table = self.table.pushScope('if')
        self.visit(node.if_body)
        self.table = self.table.popScope()
        if node.else_body:
            self.table = self.table.pushScope('else')
            self.visit(node.else_body)
            self.table = self.table.popScope()

    def visit_While(self, node):
        self.visit(node.cond)
        self.loop_nesting += 1
        self.table = self.table.pushScope('while')
        self.visit(node.body)
        self.table = self.table.popScope()
        self.loop_nesting -= 1

    def visit_For(self, node):
        start_type = self.visit(node.start)
        end_type = self.visit(node.end)

        if not isinstance(start_type, IntType) or not isinstance(end_type, IntType):
            self.print_error(node, "Range bounds must be integers")

        self.loop_nesting += 1
        self.table = self.table.pushScope('for')
        # Iterator pętli jest widoczny w środku jako Int
        self.table.put(node.var, VariableSymbol(node.var, IntType()))
        
        self.visit(node.body)
        
        self.table = self.table.popScope()
        self.loop_nesting -= 1

    def visit_Break(self, node):
        if self.loop_nesting == 0:
            self.print_error(node, "'break' instruction used outside a loop")

    def visit_Continue(self, node):
        if self.loop_nesting == 0:
            self.print_error(node, "'continue' instruction used outside a loop")

    def visit_Return(self, node):
        self.visit(node.expression)
        
    def visit_Print(self, node):
        for arg in node.args:
            self.visit(arg)
    
    def visit_Instructions_List(self, node):
        for instr in node.instructions:
            self.visit(instr)