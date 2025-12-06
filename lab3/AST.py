

class Node(object):
    pass


class IntNum(Node):
    def __init__(self, value):
        self.value = value

class FloatNum(Node):

    def __init__(self, value):
        self.value = value

class Variable(Node):
    def __init__(self, name):
        self.name = name

class String(Node):
    def __init__(self, value):
        self.value = value

class BinExpr(Node):
    def __init__(self, op, left, right):
        self.op = op
        self.left = left
        self.right = right

# klasa na wszelkie listy, żeby można je było wypisywać bezpośrednio przez printTree
class Instructions_List(Node):
    def __init__(self, instructions):
        self.instructions = instructions

class Matrix(Node):
    def __init__(self, value):
        self.value = value

class Vector(Node):
    def __init__(self, value):
        self.value = value

class Reference(Node):
    def __init__(self, name, indices):
        self.name = name
        self.indices = indices


class Assignment(Node):
    def __init__(self, op, var, expression):
        self.op = op
        self.var = var
        self.expression = expression

# minus and transposition
class UnaryExpression(Node):
    def __init__(self, op, operand):
        self.op = op
        self.operand = operand

class MatrixFunction(Node):
    def __init__(self, name, arg):
        self.name = name
        self.arg = arg
    
        
class If(Node):
    def __init__(self, cond, if_body, else_body=None):
        self.cond = cond
        self.if_body = if_body
        self.else_body = else_body

class While(Node):
    def __init__(self, cond, body):
        self.cond = cond
        self.body = body

class For(Node):
    def __init__(self, var, start, end, body):
        self.var = var
        self.start = start
        self.end = end
        self.body = body

class Print(Node):
    def __init__(self, args):
        self.args = args

class Return(Node):
    def __init__(self, expression):
        self.expression = expression

class Break(Node):
    def __init__(self):
        super().__init__()

class Continue(Node):
    def __init__(self):
        super().__init__()


class Error(Node):
    def __init__(self):
        pass
      
