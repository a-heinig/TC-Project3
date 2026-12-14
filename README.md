# Mini-SCW: Project3
Lexical Analyzer for the the SCW Language

Run instructions (run from project folder):

Type the follwing into the terminal: python3 main.py tests/test#.scw

the "#" is to be replaced with a number ranging from 1 through 8 to pull that specific file.

The output will also appear in the terminal. 

Reference teh test table in the report to identify purpose of the tests. 

There are no dependencies.

## AI Usage Disclaimer - Code

I used Claude Code (Anthropic's AI assistant, in VS Code) while building the parser and interpreter. My ground rule was that it should not write the core code for me, while tests and small fixes were allowed when I asked for them. This summary was written by the AI from that session.

### How it helped
- Explained concepts: classes and objects, `parse`, token tuples, the `current` / `expected` / `advance` methods, loops, dictionaries, tree nodes, and the visitor pattern.
- Reviewed my code and pointed out bugs, usually by line number.
- Outlined approaches, mostly as pseudocode, for statements, blocks, `if`/`else`, operator precedence, parentheses and connecting `main.py`.

### Code it showed me in chat
It also showed short examples that I then typed or adapted into my own files, including:
- the identifier-or-integer check and the `while` loop conditions in the parser
- the `visit` / `genericVisit` dispatch and the `visit_expression`, `visit_INTEGER` and `visit_assignment` methods in the interpreter after adaptation from the https://ruslanspivak.com/lsbasi-part1/
- assorted one-line fixes (for example semicolon checks and storing variables)

### Changes it made directly to the files
- `parser.py`: wrote the test section; added the `ParseError` class; wrote the "expected a statement" error message; made `parseBlock` collect and return its statements.
- `interpreter.py`: wrote the test section; wrote the error messages for undeclared and redeclared variables in `visit_IDENTIFIER` and `visit_declare`.
- `lexer.py`: fixed the lexical error message so it shows only the unexpected character.
- `tests/`: added expected-output comments to `test6.scw` and `test8.scw`.
- `README.md`: added this section.


