# --------------- AI

class ParseError(Exception):
    pass


class Parser: 
    def __init__ (self, tokens):
        self.tokens = tokens
        self.position = 0
    def current(self):
        return self.tokens[self.position]

    def advance(self):
        token = self.tokens[self.position]
        self.position += 1
        return token

    def expected(self, type, value=None):
        token = self.current()
        # Something doesn't seem correct with this
        if token[0] != type or (value is not None and token[1] != value):
            wanted = value if value is not None else type
            found = token[1] if token[0] != "EOF" else "end of file"
            
            raise ParseError(f"Syntax error at line {token[2]}, column {token[3]}: "
                             f"expected {wanted}, found {found!r}")
        return self.advance()
    
# -- END AI



    # ---------------
    # Based off of  https://ruslanspivak.com/lsbasi-part2/

    def parseExpression(self):
        left = self.parseFactor()
        
        current = self.current()
        
        operator = current
        
        while operator[1] in ("+", "-"):
        
            if operator[1] == "+":
                self.expected("OPERATOR","+")
            else:
                self.expected("OPERATOR","-")
                
            right = self.parseFactor()
            left = ("expression", left, operator, right)
            
            operator = self.current()
        
        return left
    
    def parseFactor(self):
            left = self.parseItem()
            
            current = self.current()
            
            operator = current
            
            while operator[1] in ("*", "/"):
            
                if (operator[1] == "*") :
                    self.expected("OPERATOR","*")
                else:
                    self.expected("OPERATOR", "/")
                    
                right = self.parseItem()
                left = ("expression", left, operator, right)
                
                operator = self.current()
            
            return left
        
    
    def parseItem(self):
       if self.current()[1] == "(":
           self.expected("SYMBOL", "(")
           
           self.current()
           inner = self.parseExpression()
           
           self.current()
           self.expected("SYMBOL", ")")
           
           return inner
           
       else: 
        current = self.current()
        
        if current[0] == "IDENTIFIER":
            item = self.expected("IDENTIFIER")
            
        else:
            item = self.expected("INTEGER")
            
        return item
            
            
    def parseAssignment(self):
        self.current()
        name = self.expected("IDENTIFIER")
        
        current = self.current()
        operator = current
        
        self.expected("OPERATOR", "=")
        
        expression = self.parseExpression()
        
        self.expected("SYMBOL", ";")
        
        return ("assignment", name, expression )
        
    def parseComparison(self):
        left = self.parseExpression()
        
        current = self.current()
        comparison = current
        
        if comparison[1] == ">":
            operator = self.expected("OPERATOR", ">")
        elif comparison[1] == "<":
            operator = self.expected("OPERATOR", "<")
        elif comparison[1] == "==":
            operator = self.expected("OPERATOR", "==")
        elif comparison[1] == "!=":
            operator = self.expected ("OPERATOR", "!=")
        elif comparison[1] == ">=":
            operator = self.expected("OPERATOR", ">=")
        else:
            operator = self.expected("OPERATOR", "<=")
            
        right = self.parseExpression()
            
        return ("comparison", left, operator, right)
            
    def parseDeclaration(self):
        self.current()
        self.expected("KEYWORD", "INTEGER")
        
        self.current()
        name = self.expected("IDENTIFIER")
        
        self.current()
        self.expected("OPERATOR", "=")
        
        self.current()
        number = self.parseExpression()
        
        self.current()
        self.expected("SYMBOL", ";")
        
        return ("declare", name, number)
    
    def parsePrint(self):
        self.current()
        self.expected("KEYWORD", "PRINT")
        
        self.current()
        expression = self.parseExpression()
        
        self.current()
        self.expected("SYMBOL", ";")
        
        return ("print", expression)
        
    def parseIf(self):
        self.current()
        self.expected("KEYWORD", "IF")
        
        self.current()
        self.expected("SYMBOL", "(")
        
        condition = self.parseComparison()
        
        self.current()
        self.expected("SYMBOL", ")")
        
        ifBlock = self.parseBlock()
        
        self.current()
        self.expected("KEYWORD", "ELSE")

        self.current()
        elseBlock = self.parseBlock()
        
        return ("if", condition, ifBlock, elseBlock)
        
        
        
    def parseBlock(self):
        self.current()
        self.expected("SYMBOL", "{")
        
        current = self.current()
        
        statements = []
        
        while current[1] != "}":
            statements.append(self.parseStatement())
            current = self.current()
        
        self.current()
        self.expected("SYMBOL", "}")
        
        return statements

    def parseStatement(self):
        keyword = self.current()
        
        if keyword[1] == "INTEGER":
            return self.parseDeclaration()
        elif keyword[1] == "IF":
            return self.parseIf()
        elif keyword[1] == "PRINT":
            return self.parsePrint()
        elif keyword[0] == "IDENTIFIER":
            return self.parseAssignment()
        else:
            found = keyword[1] if keyword[0] != "EOF" else "end of file"
            raise ParseError(f"Syntax error at line {keyword[2]}, column {keyword[3]}: "
                             f"expected a statement, found {found!r}")
            
        
            
        
        
        
    def parseProgram(self):
        statements = []
        
        while self.current()[0] != "EOF":
            statement = self.parseStatement()
            statements.append(statement)
            
        return ("program", statements)
        
            
            
        
        

def parse(tokenList):
    parser = Parser(tokenList)
    #return parser.parseExpression() # this will get replaced with parseProgram
    return parser.parseProgram() 


    
    
# -------- TEST (written by AI) --------

# (method, source, should it be accepted?)
# Rule: statements consume their ";" but expressions and comparisons do not.
TEST_CASES = [
    ("parseExpression", "3 + 4", True),
    ("parseExpression", "3 - 4", True),
    ("parseExpression", "3 * 4", True),
    ("parseExpression", "3 / 4", True),
    ("parseExpression", "5", True),
    ("parseExpression", "1 + 2 + 3", True),
    ("parseExpression", "3 +", False),

    ("parseComparison", "x > 4", True),
    ("parseComparison", "x < 4", True),
    ("parseComparison", "x == 4", True),
    ("parseComparison", "x != 4", True),
    ("parseComparison", "x >= 4", True),
    ("parseComparison", "x <= y", True),
    ("parseComparison", "x + 4", False),

    ("parseDeclaration", "INTEGER x = 5;", True),
    ("parseDeclaration", "INTEGER x 5;", False),

    ("parseAssignment", "x = 3 + 4;", True),
    ("parseAssignment", "x = 5;", True),
    ("parseAssignment", "x 5;", False),

    ("parsePrint", "PRINT x;", True),
    ("parsePrint", "PRINT 3 + 4;", True),
    ("parsePrint", "PRINT x", False),

    ("parseStatement", "INTEGER x = 5;", True),
    ("parseStatement", "x = 5;", True),
    ("parseStatement", "PRINT x;", True),
    ("parseStatement", "IF (x > 0) { } ELSE { }", True),
    ("parseStatement", "+ 5;", False),

    ("parseBlock", "{ }", True),
    ("parseBlock", "{ x = 1; y = 2; }", True),
    ("parseBlock", "{ x = 1;", False),

    ("parseIf", "IF (x > 0) { x = 1; }", False),  # ELSE is required
    ("parseIf", "IF (x > 0) { x = 1; } ELSE { x = 2; y = 3; }", True),
    ("parseIf", "IF x > 0 { }", False),
]


def runTest(method, source, shouldAccept):
    from lexer import tokenize
    parser = Parser(tokenize(source))

    try:
        getattr(parser, method)()
    except ParseError as error:
        return not shouldAccept, f"rejected: {error}"
    except Exception as error:
        # Any other exception is a bug in the parser, even for bad input
        return False, f"crashed: {type(error).__name__}: {error}"

    if parser.current()[0] != "EOF":
        return False, f"stopped early at {parser.current()[1]!r}"
    return shouldAccept, "accepted"


if __name__ == "__main__":
    passed = 0
    for method, source, shouldAccept in TEST_CASES:
        ok, detail = runTest(method, source, shouldAccept)
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  {method:17} {source!r}  ({detail})")
        print()
    print(f"\n{passed}/{len(TEST_CASES)} passed")
