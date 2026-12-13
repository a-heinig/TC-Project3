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

    def eat (self, tokenType):
        if current == tokenType:
            current = self.advance()
        else:
            self.error()

    def parseExpression(self):
        left = self.current()
        self.expected("INTEGER")
        
        current = self.current()
        
        operator = current
        if operator[1] == "+":
            self.expected("OPERATOR","+")
        elif (operator[1] == "-"):
            self.expected("OPERATOR","-")
        elif (operator[1] == "*") :
            self.expected("OPERATOR","*")
        else:
            self.expected("OPERATOR", "/")
        
        right = self.current()
        self.expected("INTEGER")
            
    def parseAssignment(self):
        left = self.current()
        self.expected("IDENTIFIER")
        
        current = self.current()
        operator = current
        
        self.expected("OPERATOR", "=")
        
        self.parseExpression()
        
        
        
    # def parseProgram
        
            
            
        
        

def parse(tokenList):
    parser = Parser(tokenList)
    return parser.parseExpression() # this will get replaced with parseProgram


    
    
# -------- TEST --------
    

def testParseExpression():
    from lexer import tokenize

    for operator in ["+", "-", "*", "/"]:
        source = f"3 {operator} 4"
        parser = Parser(tokenize(source))

        parser.parseExpression()

        # INTEGER, OPERATOR, INTEGER should all be consumed
        assert parser.position == 3, f"{source!r}: stopped at position {parser.position}, expected 3"
        assert parser.current()[0] == "EOF", f"{source!r}: left over token {parser.current()}"
        print(f"PASS: {source}")


if __name__ == "__main__":
    testParseExpression()
