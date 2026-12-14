# Made referencing https://ruslanspivak.com/lsbasi-part7/
# Anything AI made will be denoted by an comment: "AI"

class NodeVisitor(object):
    def visit(self, node):
        methodName = 'visit_' + node[0]
        visitor = getattr(self, methodName, self.genericVisit)
        
        return visitor(node)

    def genericVisit(self, node):
        raise Exception('No visit_{} method'.format(node[0]))
    
class SemanticError(Exception):
    pass

class Interepreter(NodeVisitor): 
    def __init__(self, parser):
        self.parser = parser
        self.variables = {}
        
    def visit_expression(self, node):
        expression, left, operator, right = node
       
        if operator[1] == "+":
            return self.visit(left) + self.visit(right)
        elif operator[1] == "-":
            return self.visit(left) - self.visit(right)
        elif operator[1] == "*":
            return self.visit(left) * self.visit(right)
        else:
            return int(self.visit(left) / self.visit(right))
    
    def visit_assignment(self, node):
        assignment, name, expression = node
        var = name[1]
        
        if var not in self.variables:
            raise Exception(f"Line {name[2]}: variable {var!r} was never declared") # Message is AI
        
        self.variables[var] = self.visit(expression)
        
    
    def visit_print(self, node):
        Print, expression = node
        
        integer = self.visit(expression)
        print(integer)
        
    def visit_comparison(self, node):
        comparison, left, operator, right = node
        leftValue = self.visit(left)
        rightValue = self.visit(right)
        
        if operator[1] == ">":
            return leftValue > rightValue
        elif operator[1] == "<":
            return leftValue < rightValue
        elif operator[1] == ">=":
            return leftValue >= rightValue
        elif operator[1] == "<=":
            return leftValue <= rightValue
        elif operator[1] == "!=":
            return leftValue != rightValue
        elif operator[1] == "==":
            return leftValue == rightValue
        
    def visit_if(self, node):
         If, condition, ifBlock, elseBlock = node
         
         conditionResult = self.visit(condition)
         
         if (conditionResult == True):
             for statement in ifBlock:
                 self.visit(statement)
        
         else:
             for statement in elseBlock:
                self.visit(statement)
                
    def visit_program(self,node):
        program, statements = node
        for statement in statements:
            self.visit(statement)
            
        
        
    
    def visit_declare(self, node):
        declare, name, number = node
        var = name[1]
        
        if var in self.variables:
            raise SemanticError(f"Semantic error at line {name[2]}, column {name[3]}: "
                                f"variable {var!r} is already declared")
        
        self.variables[var] = self.visit(number)
        
    
    
    
        
        
        
    def visit_IDENTIFIER(self, node):
            if node[1] not in self.variables: 
                raise SemanticError(f"Semantic error at line {node[2]}, column {node[3]}: "
                                    f"variable {node[1]!r} was never declared")
            
            else:
                return self.variables[node[1]]
            
    
    def visit_INTEGER(self, node):
        return int(node[1])
    
    def interpret (self):
        tree = self.parser.parseProgram()
        return self.visit(tree)
         

# -------- TEST (written by AI) --------

# (source program, lines it should print)
OUTPUT_CASES = [
    ("PRINT 3 + 4;", ["7"]),
    ("PRINT 10 - 4;", ["6"]),
    ("PRINT 3 * 4;", ["12"]),
    ("PRINT 7 / 2;", ["3"]),
    ("PRINT 5;", ["5"]),
    ("PRINT 1 + 2 + 3;", ["6"]),

    ("INTEGER x = 5; PRINT x;", ["5"]),
    ("INTEGER x = 2 * 3; PRINT x;", ["6"]),
    ("INTEGER x = 5; x = x + 1; PRINT x;", ["6"]),

    ("IF (2 > 1) { PRINT 1; } ELSE { }", ["1"]),
    ("IF (2 < 1) { PRINT 1; } ELSE { }", []),
    ("IF (2 > 1) { PRINT 1; } ELSE { PRINT 0; }", ["1"]),
    ("IF (2 < 1) { PRINT 1; } ELSE { PRINT 0; PRINT 2; }", ["0", "2"]),
]

# (source program, text the error message should contain)
ERROR_CASES = [
    ("y = 1 + 1;", "'y'"),       # assigned but never declared
    ("PRINT y;", "'y'"),         # used but never declared
    ("PRINT 4 / 0;", "zero"),    # division by zero
]


def runProgram(source):
    import io
    from contextlib import redirect_stdout
    from lexer import tokenize
    from parser import Parser

    output = io.StringIO()
    with redirect_stdout(output):
        Interepreter(Parser(tokenize(source))).interpret()
    return output.getvalue().split()


if __name__ == "__main__":
    from parser import ParseError

    passed = 0

    for source, expected in OUTPUT_CASES:
        try:
            actual = runProgram(source)
            ok, detail = actual == expected, f"printed {actual}, expected {expected}"
        except Exception as error:
            ok, detail = False, f"{type(error).__name__}: {error}"
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  {source!r}  ({detail})\n")

    for source, expectedText in ERROR_CASES:
        try:
            runProgram(source)
            ok, detail = False, "ran without an error"
        except ParseError as error:
            # These programs are valid syntax, so the parser should accept them
            ok, detail = False, f"ParseError: {error}"
        except Exception as error:
            ok = expectedText in str(error)
            detail = f"{type(error).__name__}: {error}"
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  {source!r}  ({detail})\n")

    print(f"{passed}/{len(OUTPUT_CASES) + len(ERROR_CASES)} passed")
