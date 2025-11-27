from sly import Parser
from LAB1.scanner import Scanner
from LAB3.AST import *

class Mparser(Parser):

    tokens = Scanner.tokens

    debugfile = 'parser.out'

    start = 'program'

    precedence = (
        ('nonassoc', 'IFX'),
        ('nonassoc', 'ELSE'),
        ('nonassoc', '<', '>', 'LE', 'GE', 'NEQ', 'EQ'),
        ('left', '+', '-'),
        ('left', 'DOTADD', 'DOTSUB'),
        ('left', '*', '/'),
        ('left', 'DOTMUL', 'DOTDIV'),
        ('right', 'UMINUS'),
        ('left', "'"),
    )

    @_('instructions_opt')
    def program(self, p):
        return p.instructions_opt

    @_('instructions')
    def instructions_opt(self, p):
        return p.instructions

    @_('')
    def instructions_opt(self, p):
        return []

    @_('instruction')
    def instructions(self, p):
        return [p.instruction]

    @_('instruction instructions')
    def instructions(self, p):
        return [p.instruction] + p.instructions

    @_('assignment ";"',
       'statement ";"',
       '"{" instructions "}"')
    def instruction(self, p):
        if p[0] == '{': # osobny przypadek dla bloku
            return p.instructions
        else:
            return p[0]

    @_('IF "(" condition ")" instruction %prec IFX')
    def instruction(self, p):
        return If(p.condition, p.instruction)
    
    @_('IF "(" condition ")" instruction ELSE instruction')
    def instruction(self, p):
        return If(p.condition, p.instruction0, p.instruction1)

    @_('WHILE "(" condition ")" instruction')
    def instruction(self, p):
        return While(p.condition, p.instruction)

    @_('FOR var "=" range instruction')
    def instruction(self, p):
        return For(p.var, p.range[0], p.range[1], p.instruction)

    @_('expression ":" expression')
    def range(self, p):
        return (p.expression0, p.expression1)

    @_('expression EQ expression',
       'expression NEQ expression',
       'expression LE expression',
       'expression GE expression',
       'expression "<" expression',
       'expression ">" expression')
    def condition(self, p):
        return BinExpr(p[1], p[0], p[2])

    @_('MULASSIGN', 'DIVASSIGN', 'SUBASSIGN', 'ADDASSIGN', '"="')
    def assignment_op(self, p):
        return p[0]

    @_('var assignment_op expression',
       'matrix_element assignment_op expression',
       'vector_element assignment_op expression')
    def assignment(self, p):
        return Assignment(p.assignment_op, p[0], p.expression)

    @_('matrix_function_name "(" INTNUM ")"')
    def matrix_function(self, p):
        return MatrixFunction(p.matrix_function_name, IntNum(p.INTNUM))

    @_('EYE', 'ONES', 'ZEROS')
    def matrix_function_name(self, p):
        return p[0]

    @_('variables ";" variables')
    def variables_matrix_init(self, p):
        return [p.variables0, p.variables1]
    
    @_('variables_matrix_init ";" variables')
    def variables_matrix_init(self, p):
        return p.variables_matrix_init + [p.variables]

    @_('"[" vectors "]"', '"[" variables_matrix_init "]"')
    def matrix(self, p):
        return Matrix(p[1])

    # rekurencja musi być rozdzielona na 2
    @_('vectors "," vector')
    def vectors(self, p):
        return p.vectors + [p.vector]

    @_('vector')
    def vectors(self, p):
        return [p.vector]

    @_('"[" variables "]"')
    def vector(self, p):
        return Vector(p.variables)
    
    # rekurencja musi być rozdzielona na 2
    @_('variables "," variable')
    def variables(self, p):
        return p.variables + [p.variable]

    @_('variable')
    def variables(self, p):
        return [p.variable]

    @_('number', 'var', 'element')
    def variable(self, p):
        return p[0]

    @_('vector_element', 'matrix_element')
    def element(self, p):
        return p[0]

    @_('ID "[" INTNUM "]"')
    def vector_element(self, p):
        return Reference(p.ID, [p.INTNUM])

    @_('ID "[" INTNUM "," INTNUM "]"')
    def matrix_element(self, p):
        return Reference(p.ID, [IntNum(p.INTNUM0), IntNum(p.INTNUM1)])

    @_('ID')
    def var(self, p):
        return Variable(p.ID)

    @_('INTNUM')
    def number(self, p):
        return IntNum(p.INTNUM)

    @_('FLOATNUM')
    def number(self, p):
        return FloatNum(p.FLOATNUM)

    @_('STRING')
    def string(self, p):
        return String(p.STRING)

    @_('expression "+" expression',
       'expression "-" expression',
       'expression "*" expression',
       'expression "/" expression',
       'expression DOTADD expression',
       'expression DOTSUB expression',
       'expression DOTMUL expression',
       'expression DOTDIV expression')
    def expression(self, p):
        return BinExpr(p[1], p[0], p[2])

    @_('variable', 'vector', 'matrix', 'matrix_function', 'uminus', 'transposition', 'string')
    def expression(self, p):
        return p[0]

    @_('"-" expression %prec UMINUS')
    def uminus(self, p):
        return UnaryExpression('-', p.expression)

    @_('expression "\'"')
    def transposition(self, p):
        return UnaryExpression('\'', p.expression)

    @_('BREAK')
    def statement(self, p):
        return Break()

    @_('CONTINUE')
    def statement(self, p):
        return Continue()

    @_('RETURN expression')
    def statement(self, p):
        return Return(p.expression)

    @_('PRINT print_vals')
    def statement(self, p):
        return Print(p.print_vals)

    # rekurencja musi być rozdzielona na 2
    @_('print_vals "," print_val')
    def print_vals(self, p):
        return p.print_vals + [p.print_val]

    @_('print_val')
    def print_vals(self, p):
        return [p.print_val]

    @_('expression')
    def print_val(self, p):
        return p.expression

    # Error handling
    def error(self, p):
        if p:
            print(f"Syntax error at line {p.lineno}: {p.type}('{p.value}')")
        else:
            print("Unexpected end of input")