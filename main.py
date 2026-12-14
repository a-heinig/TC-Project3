import sys

# Used AI as reference
from lexer import tokenize, LexError

if len(sys.argv) != 2:
     print("Usage: python3 main.py <source file>")
     sys.exit(1)

with open(sys.argv[1]) as file:
    source = file.read()

try:
    tokens = tokenize(source)
except LexError as error:
    print(error)
    sys.exit(1)

# Pulled from test on interpreter.py

from parser import Parser, ParseError
from interpreter import Interpreter, SemanticError

try:
    parser = Parser(tokens)
    interpreter = Interpreter(parser)
    interpreter.interpret()
except ParseError as error:
    print(error)
    sys.exit(1)
except SemanticError as error:
    print(error)
    sys.exit(1)
