import re

class LexError(Exception):
    pass
    

PATTERNS = [
    ("COMMENT", r"//[^\n]*"),
    ("SPACE", r"\s+"),
    ("KEYWORD", r"\b(?:IF|ELSE|PRINT|INTEGER)\b"),
    ("IDENTIFIER", r"\b[a-zA-Z][a-zA-Z0-9_]*\b"),
    ("INTEGER", r"[0-9]+"),
    ("OPERATOR", r"==|!=|<=|>=|<|>|=|\+|-|\*|/"),
    ("SYMBOL", r"[(){};]")
]

# Start AI Code ref. :(

Compiled = [(type, re.compile(pattern)) for type, pattern in PATTERNS]

 
def tokenize(scwfile): 
    tokens = []
    position = 0
    line = 1
    start = 0
    
    while (position < len(scwfile)) :
        
        for type, pattern in Compiled:

            match = pattern.match(scwfile, position)
            if match: 
                break
        else :
            column = position - start + 1
            raise LexError(f"There was a lexical error at line {line}, column {column}: " f"Unexpected Character {scwfile, position!r}")
            
        text = match.group()
        
        if type not in ("SPACE", "COMMENT"):
            tokens.append(((type, text, line, position - start + 1)))
        
        newlines = text.count("\n")
        if newlines: 
            line += newlines
            start = position +text.rfind("\n") + 1
            
        position = match.end()
        
    tokens.append(("EOF", "", line, position - start + 1))
    return tokens