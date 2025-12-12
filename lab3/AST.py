class Node(object):
    def __init__(self, line=0):
        self.lineno = line

class IntNum(Node):
    def __init__(self, value, line=0):
        super().__init__(line)
        self.value = value

class FloatNum(Node):
    def __init__(self, value, line=0):
        super().__init__(line)
        self.value = value

class Variable(Node):
    def __init__(self, name, line=0):
        super().__init__(line)
        self.name = name

class String(Node):
    def __init__(self, value, line=0):
        super().__init__(line)
        self.value = value

class BinExpr(Node):
    def __init__(self, op, left, right, line=0):
        super().__init__(line)
        self.op = op
        self.left = left
        self.right = right

class Instructions_List(Node):
    def __init__(self, instructions, line=0):
        super().__init__(line)
        self.instructions = instructions

class Matrix(Node):
    def __init__(self, value, line=0):
        super().__init__(line)
        self.value = value

class Vector(Node):
    def __init__(self, value, line=0):
        super().__init__(line)
        self.value = value

class Reference(Node):
    def __init__(self, name, indices, line=0):
        super().__init__(line)
        self.name = name
        self.indices = indices

class Assignment(Node):
    def __init__(self, op, var, expression, line=0):
        super().__init__(line)
        self.op = op
        self.var = var
        self.expression = expression

class UnaryExpression(Node):
    def __init__(self, op, operand, line=0):
        super().__init__(line)
        self.op = op
        self.operand = operand

class MatrixFunction(Node):
    def __init__(self, name, arg, line=0):
        super().__init__(line)
        self.name = name
        self.arg = arg

class If(Node):
    def __init__(self, cond, if_body, else_body=None, line=0):
        super().__init__(line)
        self.cond = cond
        self.if_body = if_body
        self.else_body = else_body

class While(Node):
    def __init__(self, cond, body, line=0):
        super().__init__(line)
        self.cond = cond
        self.body = body

class For(Node):
    def __init__(self, var, start, end, body, line=0):
        super().__init__(line)
        self.var = var
        self.start = start
        self.end = end
        self.body = body

class Print(Node):
    def __init__(self, args, line=0):
        super().__init__(line)
        self.args = args

class Return(Node):
    def __init__(self, expression, line=0):
        super().__init__(line)
        self.expression = expression

class Break(Node):
    def __init__(self, line=0):
        super().__init__(line)

class Continue(Node):
    def __init__(self, line=0):
        super().__init__(line)

class Error(Node):
    def __init__(self, line=0):
        super().__init__(line)