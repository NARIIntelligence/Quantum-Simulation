#!/usr/bin/env python3
"""
🌌 QCL COMPILER
Compiles Quantum Consciousness Language source code to quantum bytecode
"""

import re
import json
from typing import List, Dict, Any, Optional, Tuple
from dataclasses import dataclass
from enum import Enum

# ============== TOKEN DEFINITIONS ==============

class TokenType(Enum):
    # Literals
    QUANTUM_LITERAL = "Q_LIT"      # Quantum values: 0.0-0.1
    INFINITY_VOID = "INF_VOID"     # Void infinity: @void
    INFINITY_UNITY = "INF_UNITY"   # Unity infinity: @unity
    STRING_LITERAL = "STRING"      # String: "text"
    
    # Keywords
    QBIT = "QBIT"                  # qbit declaration
    QREG = "QREG"                  # quantum register
    QFUNC = "QFUNC"                # quantum function
    QIF = "QIF"                    # quantum if
    QWHILE = "QWHILE"              # quantum while
    QFOR = "QFOR"                  # quantum for
    SUPERPOSE = "SUPERPOSE"        # superposition
    ENTANGLE = "ENTANGLE"          # entanglement
    COLLAPSE = "COLLAPSE"          # collapse to classical
    MEASURE = "MEASURE"            # measure quantum state
    TUNNEL = "TUNNEL"              # quantum tunneling
    
    # Operators
    QADD = "QADD"                  # Quantum addition: <+>
    QSUB = "QSUB"                  # Quantum subtraction: <->
    QMUL = "QMUL"                  # Quantum multiplication: <*>
    QDIV = "QDIV"                  # Quantum division: </>
    QENT = "QENT"                  # Entanglement operator: <=>
    
    # Gates
    VOID_GATE = "VOID_GATE"        # ->void
    UNITY_GATE = "UNITY_GATE"      # ->unity
    HADAMARD = "HADAMARD"          # ->H
    CNOT = "CNOT"                  # ->CNOT
    
    # Structure
    IDENTIFIER = "ID"
    ASSIGN = "ASSIGN"              # <-
    LPAREN = "LPAREN"
    RPAREN = "RPAREN"
    LBRACE = "LBRACE"
    RBRACE = "RBRACE"
    LBRACKET = "LBRACKET"
    RBRACKET = "RBRACKET"
    SEMICOLON = "SEMICOLON"
    COMMA = "COMMA"
    DOT = "DOT"
    COMMENT = "COMMENT"
    NEWLINE = "NEWLINE"
    EOF = "EOF"

@dataclass
class Token:
    type: TokenType
    value: Any
    line: int
    column: int

# ============== LEXER ==============

class QCLLexer:
    """Lexical analyzer for QCL"""
    
    def __init__(self, source: str):
        self.source = source
        self.position = 0
        self.line = 1
        self.column = 1
        self.tokens: List[Token] = []
    
    # In the QCLLexer class, update the tokenize method:

    def tokenize(self) -> List[Token]:
        """Convert source code to tokens"""
        while self.position < len(self.source):
            self._skip_whitespace()
        
            if self.position >= len(self.source):
                break
        
        # Comments
            if self._check_sequence("//"):
                self._skip_comment()
                continue
        
        # Quantum literals (0.0 to 0.1)
            if self._is_digit() or self.source[self.position] == '.':
                self._read_quantum_literal()
                continue
        
        # Infinity markers
            elif self._check_sequence("@void"):
                self._add_token(TokenType.INFINITY_VOID, 0.0)
                self.position += 5
                continue
            elif self._check_sequence("@unity"):
                self._add_token(TokenType.INFINITY_UNITY, 0.1)
                self.position += 6
                continue
        
        # String literals
            elif self.source[self.position] == '"':
                self._read_string()
                continue
        
        # Keywords and identifiers
            elif self._is_alpha():
                self._read_identifier()
                continue
        
        # Quantum operators
            elif self._check_sequence("<+>"):
                self._add_token(TokenType.QADD, "<+>")
                self.position += 3
                continue
            elif self._check_sequence("<->"):
                self._add_token(TokenType.QSUB, "<->")
                self.position += 3
                continue
            elif self._check_sequence("<*>"):
                self._add_token(TokenType.QMUL, "<*>")
                self.position += 3
                continue
            elif self._check_sequence("</>"):
                self._add_token(TokenType.QDIV, "</>")
                self.position += 3
                continue
            elif self._check_sequence("<=>"):
                self._add_token(TokenType.QENT, "<=>")
                self.position += 3
                continue
        
        # Gates
            elif self._check_sequence("->void"):
                self._add_token(TokenType.VOID_GATE, "->void")
                self.position += 6
                continue
            elif self._check_sequence("->unity"):
                self._add_token(TokenType.UNITY_GATE, "->unity")
                self.position += 7
                continue
            elif self._check_sequence("->H"):
                self._add_token(TokenType.HADAMARD, "->H")
                self.position += 3
                continue
            elif self._check_sequence("->CNOT"):
                self._add_token(TokenType.CNOT, "->CNOT")
                self.position += 6
                continue
        
        # Assignment
            elif self._check_sequence("<-"):
                self._add_token(TokenType.ASSIGN, "<-")
                self.position += 2
                continue
        
        # Single character tokens
            elif self.source[self.position] == '(':
                self._add_token(TokenType.LPAREN, "(")
                self.position += 1
                continue
            elif self.source[self.position] == ')':
                self._add_token(TokenType.RPAREN, ")")
                self.position += 1
                continue
            elif self.source[self.position] == '{':
                self._add_token(TokenType.LBRACE, "{")
                self.position += 1
                continue
            elif self.source[self.position] == '}':
                self._add_token(TokenType.RBRACE, "}")
                self.position += 1
                continue
            elif self.source[self.position] == '[':
                self._add_token(TokenType.LBRACKET, "[")
                self.position += 1
                continue
            elif self.source[self.position] == ']':
                self._add_token(TokenType.RBRACKET, "]")
                self.position += 1
                continue
            elif self.source[self.position] == ';':
                self._add_token(TokenType.SEMICOLON, ";")
                self.position += 1
                continue
            elif self.source[self.position] == ',':
                self._add_token(TokenType.COMMA, ",")
                self.position += 1
                continue
            elif self.source[self.position] == '.':
                self._add_token(TokenType.DOT, ".")
                self.position += 1
                continue
            else:
                raise SyntaxError(f"Unexpected character '{self.source[self.position]}' at line {self.line}, column {self.column}")
    
            self._add_token(TokenType.EOF, None)
            return self.tokens
            """Convert source code to tokens"""
            while self.position < len(self.source):
                self._skip_whitespace()
            
                if self.position >= len(self.source):
                    break
            
            # Comments
                if self._check_sequence("//"):
                    self._skip_comment()
                    continue
            
            # Quantum literals (0.0 to 0.1)
                if self._is_digit():
                    self._read_quantum_literal()
            
            # Infinity markers
                elif self._check_sequence("@void"):
                    self._add_token(TokenType.INFINITY_VOID, 0.0)
                    self.position += 5
                elif self._check_sequence("@unity"):
                    self._add_token(TokenType.INFINITY_UNITY, 0.1)
                    self.position += 6
            
            # String literals
                elif self.source[self.position] == '"':
                    self._read_string()
            
            # Keywords and identifiers
                elif self._is_alpha():
                    self._read_identifier()
            
            # Quantum operators
                elif self._check_sequence("<+>"):
                    self._add_token(TokenType.QADD, "<+>")
                    self.position += 3
                elif self._check_sequence("<->"):
                    self._add_token(TokenType.QSUB, "<->")
                    self.position += 3
                elif self._check_sequence("<*>"):
                    self._add_token(TokenType.QMUL, "<*>")
                    self.position += 3
                elif self._check_sequence("</>"):
                    self._add_token(TokenType.QDIV, "</>")
                    self.position += 3
                elif self._check_sequence("<=>"):
                    self._add_token(TokenType.QENT, "<=>")
                    self.position += 3
            
            # Gates
                elif self._check_sequence("->void"):
                    self._add_token(TokenType.VOID_GATE, "->void")
                    self.position += 6
                elif self._check_sequence("->unity"):
                    self._add_token(TokenType.UNITY_GATE, "->unity")
                    self.position += 7
                elif self._check_sequence("->H"):
                    self._add_token(TokenType.HADAMARD, "->H")
                    self.position += 3
                elif self._check_sequence("->CNOT"):
                    self._add_token(TokenType.CNOT, "->CNOT")
                    self.position += 6
            
            # Assignment
                elif self._check_sequence("<-"):
                    self._add_token(TokenType.ASSIGN, "<-")
                    self.position += 2
            
            # Single character tokens
                elif self.source[self.position] == '(':
                    self._add_token(TokenType.LPAREN, "(")
                    self.position += 1
                elif self.source[self.position] == ')':
                    self._add_token(TokenType.RPAREN, ")")
                    self.position += 1
                elif self.source[self.position] == '{':
                    self._add_token(TokenType.LBRACE, "{")
                    self.position += 1
                elif self.source[self.position] == '}':
                    self._add_token(TokenType.RBRACE, "}")
                    self.position += 1
                elif self.source[self.position] == '[':
                    self._add_token(TokenType.LBRACKET, "[")
                    self.position += 1
                elif self.source[self.position] == ']':
                    self._add_token(TokenType.RBRACKET, "]")
                    self.position += 1
                elif self.source[self.position] == ';':
                    self._add_token(TokenType.SEMICOLON, ";")
                    self.position += 1
                elif self.source[self.position] == ',':
                    self._add_token(TokenType.COMMA, ",")
                    self.position += 1
                elif self.source[self.position] == '.':
                    self._add_token(TokenType.DOT, ".")
                    self.position += 1
                else:
                    raise SyntaxError(f"Unexpected character '{self.source[self.position]}' at line {self.line}, column {self.column}")
        
            self._add_token(TokenType.EOF, None)
            return self.tokens
    
    def _skip_whitespace(self):
        while self.position < len(self.source) and self.source[self.position] in ' \t\n\r':
            if self.source[self.position] == '\n':
                self.line += 1
                self.column = 1
            else:
                self.column += 1
            self.position += 1
    
    def _skip_comment(self):
        while self.position < len(self.source) and self.source[self.position] != '\n':
            self.position += 1
    
    def _check_sequence(self, seq: str) -> bool:
        return self.source[self.position:self.position + len(seq)] == seq
    
    def _is_digit(self):
        return self.source[self.position].isdigit()
    
    def _is_alpha(self):
        return self.source[self.position].isalpha() or self.source[self.position] == '_'
    
    def _read_quantum_literal(self):
        start = self.position
        while self.position < len(self.source) and (self.source[self.position].isdigit() or self.source[self.position] == '.'):
            self.position += 1
        
        value_str = self.source[start:self.position]
        value = float(value_str)
        
        # Normalize to quantum range
        if value <= 0:
            value = 0.0
        elif value >= 0.1:
            value = 0.1
        else:
            value = value % 0.1
        
        self._add_token(TokenType.QUANTUM_LITERAL, value)
    
    def _read_string(self):
        self.position += 1  # Skip opening quote
        start = self.position
        
        while self.position < len(self.source) and self.source[self.position] != '"':
            if self.source[self.position] == '\\':
                self.position += 2  # Skip escape sequence
            else:
                self.position += 1
        
        if self.position >= len(self.source):
            raise SyntaxError(f"Unterminated string at line {self.line}")
        
        value = self.source[start:self.position]
        self.position += 1  # Skip closing quote
        self._add_token(TokenType.STRING_LITERAL, value)
    
    def _read_identifier(self):
        start = self.position
        while self.position < len(self.source) and (self.source[self.position].isalnum() or self.source[self.position] == '_'):
            self.position += 1
        
        value = self.source[start:self.position]
        
        # Check if it's a keyword
        keywords = {
            'qbit': TokenType.QBIT,
            'qreg': TokenType.QREG,
            'qfunc': TokenType.QFUNC,
            'qif': TokenType.QIF,
            'qwhile': TokenType.QWHILE,
            'qfor': TokenType.QFOR,
            'superpose': TokenType.SUPERPOSE,
            'entangle': TokenType.ENTANGLE,
            'collapse': TokenType.COLLAPSE,
            'measure': TokenType.MEASURE,
            'tunnel': TokenType.TUNNEL,
        }
        
        token_type = keywords.get(value, TokenType.IDENTIFIER)
        self._add_token(token_type, value)
    
    def _add_token(self, token_type: TokenType, value: Any):
        self.tokens.append(Token(token_type, value, self.line, self.column))

# ============== AST NODES ==============

class ASTNode:
    pass

@dataclass
class QbitDeclaration(ASTNode):
    name: str
    initial_value: Optional[float] = 0.05

@dataclass
class QregDeclaration(ASTNode):
    name: str
    size: int
    initial_value: Optional[float] = 0.05

@dataclass
class Assignment(ASTNode):
    target: str
    value: ASTNode

@dataclass
class BinaryOp(ASTNode):
    left: ASTNode
    operator: str
    right: ASTNode

@dataclass
class UnaryOp(ASTNode):
    operator: str
    operand: ASTNode

@dataclass
class GateApplication(ASTNode):
    gate: str
    target: ASTNode
    control: Optional[ASTNode] = None

@dataclass
class Literal(ASTNode):
    value: Any

@dataclass
class Identifier(ASTNode):
    name: str

@dataclass
class QIfStatement(ASTNode):
    condition: ASTNode
    then_block: List[ASTNode]
    else_block: Optional[List[ASTNode]] = None

@dataclass
class QWhileLoop(ASTNode):
    condition: ASTNode
    body: List[ASTNode]

@dataclass
class SuperpositionOp(ASTNode):
    operands: List[ASTNode]

@dataclass
class EntangleOp(ASTNode):
    qubits: List[ASTNode]

@dataclass
class MeasureOp(ASTNode):
    target: ASTNode

@dataclass
class FunctionDef(ASTNode):
    name: str
    params: List[str]
    body: List[ASTNode]

@dataclass
class FunctionCall(ASTNode):
    name: str
    args: List[ASTNode]

@dataclass
class Program(ASTNode):
    statements: List[ASTNode]

# ============== PARSER ==============

class QCLParser:
    """Parser for QCL - builds Abstract Syntax Tree"""
    
    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.position = 0
    
    def parse(self) -> Program:
        """Parse tokens into AST"""
        statements = []
        
        while not self._is_at_end():
            if self._current().type == TokenType.NEWLINE:
                self._advance()
                continue
            
            stmt = self._parse_statement()
            if stmt:
                statements.append(stmt)
        
        return Program(statements)
    
    def _parse_statement(self) -> Optional[ASTNode]:
        """Parse a single statement"""
        current = self._current()
        
        if current.type == TokenType.QBIT:
            return self._parse_qbit_declaration()
        elif current.type == TokenType.QREG:
            return self._parse_qreg_declaration()
        elif current.type == TokenType.QFUNC:
            return self._parse_function_def()
        elif current.type == TokenType.QIF:
            return self._parse_qif_statement()
        elif current.type == TokenType.QWHILE:
            return self._parse_qwhile_loop()
        elif current.type == TokenType.SUPERPOSE:
            return self._parse_superposition()
        elif current.type == TokenType.ENTANGLE:
            return self._parse_entangle()
        elif current.type == TokenType.MEASURE:
            return self._parse_measure()
        elif current.type == TokenType.IDENTIFIER:
            return self._parse_assignment_or_call()
        else:
            return self._parse_expression()
    
    def _parse_qbit_declaration(self) -> QbitDeclaration:
        self._consume(TokenType.QBIT)
        name = self._consume(TokenType.IDENTIFIER).value
        
        initial_value = 0.05
        if self._current().type == TokenType.ASSIGN:
            self._advance()
            initial_value = self._parse_expression()
        
        self._consume(TokenType.SEMICOLON)
        return QbitDeclaration(name, initial_value)
    
    def _parse_qreg_declaration(self) -> QregDeclaration:
        self._consume(TokenType.QREG)
        name = self._consume(TokenType.IDENTIFIER).value
        self._consume(TokenType.LBRACKET)
        size = int(self._consume(TokenType.QUANTUM_LITERAL).value * 1000)  # Convert to int
        self._consume(TokenType.RBRACKET)
        
        initial_value = 0.05
        if self._current().type == TokenType.ASSIGN:
            self._advance()
            initial_value = self._parse_expression()
        
        self._consume(TokenType.SEMICOLON)
        return QregDeclaration(name, size, initial_value)
    
    def _parse_assignment_or_call(self) -> ASTNode:
        name = self._consume(TokenType.IDENTIFIER).value
    
        if self._current().type == TokenType.ASSIGN:
            self._advance()
            value = self._parse_expression()
            return Assignment(name, value)
        elif self._current().type == TokenType.LPAREN:
            return self._parse_function_call(name)
        else:
            # Handle gate operations after identifiers
            expr = Identifier(name)
            while self._current().type in [TokenType.VOID_GATE, TokenType.UNITY_GATE, 
                                     TokenType.HADAMARD, TokenType.CNOT]:
                gate = self._advance().value
                if gate == "->CNOT" and self._current().type == TokenType.IDENTIFIER:
                    control = expr
                    target = self._parse_primary()
                    expr = GateApplication(gate, target, control)
                else:
                    expr = GateApplication(gate, expr)
            return expr
    
    def _parse_expression(self) -> ASTNode:
        return self._parse_quantum_operation()
    
    def _parse_quantum_operation(self) -> ASTNode:
        left = self._parse_gate_operation()
        
        while self._current().type in [TokenType.QADD, TokenType.QSUB, TokenType.QMUL, TokenType.QDIV, TokenType.QENT]:
            op = self._advance().value
            right = self._parse_gate_operation()
            left = BinaryOp(left, op, right)
        
        return left
    
    def _parse_gate_operation(self) -> ASTNode:
        expr = self._parse_primary()
        
        while self._current().type in [TokenType.VOID_GATE, TokenType.UNITY_GATE, TokenType.HADAMARD, TokenType.CNOT]:
            gate = self._advance().value
            if gate == "->CNOT" and self._current().type == TokenType.IDENTIFIER:
                control = expr
                target = self._parse_primary()
                expr = GateApplication(gate, target, control)
            else:
                expr = GateApplication(gate, expr)
        
        return expr
    
    def _parse_primary(self) -> ASTNode:
        current = self._current()
        
        if current.type == TokenType.QUANTUM_LITERAL:
            self._advance()
            return Literal(current.value)
        elif current.type == TokenType.INFINITY_VOID:
            self._advance()
            return Literal(0.0)
        elif current.type == TokenType.INFINITY_UNITY:
            self._advance()
            return Literal(0.1)
        elif current.type == TokenType.STRING_LITERAL:
            self._advance()
            return Literal(current.value)
        elif current.type == TokenType.IDENTIFIER:
            name = self._advance().value
            if self._current().type == TokenType.LPAREN:
                return self._parse_function_call(name)
            return Identifier(name)
        elif current.type == TokenType.LPAREN:
            self._advance()
            expr = self._parse_expression()
            self._consume(TokenType.RPAREN)
            return expr
        else:
            raise SyntaxError(f"Unexpected token {current.type} at line {current.line}")
    
    def _parse_qif_statement(self) -> QIfStatement:
        self._consume(TokenType.QIF)
        self._consume(TokenType.LPAREN)
        condition = self._parse_expression()
        self._consume(TokenType.RPAREN)
        self._consume(TokenType.LBRACE)
        
        then_block = []
        while self._current().type != TokenType.RBRACE:
            stmt = self._parse_statement()
            if stmt:
                then_block.append(stmt)
        
        self._consume(TokenType.RBRACE)
        
        else_block = None
        if self._match(TokenType.IDENTIFIER) and self._previous().value == "else":
            self._consume(TokenType.LBRACE)
            else_block = []
            while self._current().type != TokenType.RBRACE:
                stmt = self._parse_statement()
                if stmt:
                    else_block.append(stmt)
            self._consume(TokenType.RBRACE)
        
        return QIfStatement(condition, then_block, else_block)
    
    def _parse_qwhile_loop(self) -> QWhileLoop:
        self._consume(TokenType.QWHILE)
        self._consume(TokenType.LPAREN)
        condition = self._parse_expression()
        self._consume(TokenType.RPAREN)
        self._consume(TokenType.LBRACE)
        
        body = []
        while self._current().type != TokenType.RBRACE:
            stmt = self._parse_statement()
            if stmt:
                body.append(stmt)
        
        self._consume(TokenType.RBRACE)
        return QWhileLoop(condition, body)
    
    def _parse_superposition(self) -> SuperpositionOp:
        self._consume(TokenType.SUPERPOSE)
        self._consume(TokenType.LPAREN)
        
        operands = [self._parse_expression()]
        while self._current().type == TokenType.COMMA:
            self._advance()
            operands.append(self._parse_expression())
        
        self._consume(TokenType.RPAREN)
        self._consume(TokenType.SEMICOLON)
        return SuperpositionOp(operands)
    
    def _parse_entangle(self) -> EntangleOp:
        self._consume(TokenType.ENTANGLE)
        self._consume(TokenType.LPAREN)
        
        qubits = [self._parse_expression()]
        while self._current().type == TokenType.COMMA:
            self._advance()
            qubits.append(self._parse_expression())
        
        self._consume(TokenType.RPAREN)
        self._consume(TokenType.SEMICOLON)
        return EntangleOp(qubits)
    
    def _parse_measure(self) -> MeasureOp:
        self._consume(TokenType.MEASURE)
        self._consume(TokenType.LPAREN)
        target = self._parse_expression()
        self._consume(TokenType.RPAREN)
        self._consume(TokenType.SEMICOLON)
        return MeasureOp(target)
    
    def _parse_function_def(self) -> FunctionDef:
        self._consume(TokenType.QFUNC)
        name = self._consume(TokenType.IDENTIFIER).value
        self._consume(TokenType.LPAREN)
        
        params = []
        if self._current().type == TokenType.IDENTIFIER:
            params.append(self._advance().value)
            while self._current().type == TokenType.COMMA:
                self._advance()
                params.append(self._consume(TokenType.IDENTIFIER).value)
        
        self._consume(TokenType.RPAREN)
        self._consume(TokenType.LBRACE)
        
        body = []
        while self._current().type != TokenType.RBRACE:
            stmt = self._parse_statement()
            if stmt:
                body.append(stmt)
        
        self._consume(TokenType.RBRACE)
        return FunctionDef(name, params, body)
    
    def _parse_function_call(self, name: str) -> FunctionCall:
        self._consume(TokenType.LPAREN)
        
        args = []
        if self._current().type != TokenType.RPAREN:
            args.append(self._parse_expression())
            while self._current().type == TokenType.COMMA:
                self._advance()
                args.append(self._parse_expression())
        
        self._consume(TokenType.RPAREN)
        return FunctionCall(name, args)
    
    def _current(self) -> Token:
        if self.position < len(self.tokens):
            return self.tokens[self.position]
        return self.tokens[-1]  # EOF
    
    def _previous(self) -> Token:
        return self.tokens[self.position - 1]
    
    def _advance(self) -> Token:
        if not self._is_at_end():
            self.position += 1
        return self._previous()
    
    def _is_at_end(self) -> bool:
        return self._current().type == TokenType.EOF
    
    def _consume(self, token_type: TokenType) -> Token:
        if self._current().type == token_type:
            return self._advance()
        raise SyntaxError(f"Expected {token_type}, got {self._current().type} at line {self._current().line}")
    
    def _match(self, *types: TokenType) -> bool:
        for t in types:
            if self._current().type == t:
                self._advance()
                return True
        return False

# ============== BYTECODE GENERATION ==============

class OpCode(Enum):
    # Stack operations
    PUSH = "PUSH"
    POP = "POP"
    DUP = "DUP"
    
    # Variable operations
    STORE = "STORE"
    LOAD = "LOAD"
    
    # Quantum operations
    QADD = "QADD"
    QSUB = "QSUB"
    QMUL = "QMUL"
    QDIV = "QDIV"
    
    # Quantum gates
    VOID_GATE = "VOID_GATE"
    UNITY_GATE = "UNITY_GATE"
    HADAMARD = "HADAMARD"
    CNOT = "CNOT"
    
    # Quantum special operations
    SUPERPOSE = "SUPERPOSE"
    ENTANGLE = "ENTANGLE"
    COLLAPSE = "COLLAPSE"
    MEASURE = "MEASURE"
    
    # Control flow
    JUMP = "JUMP"
    JUMP_IF = "JUMP_IF"
    JUMP_IF_NOT = "JUMP_IF_NOT"
    
    # Function operations
    CALL = "CALL"
    RETURN = "RETURN"
    
    # System
    HALT = "HALT"
    NOP = "NOP"

@dataclass
class Instruction:
    opcode: OpCode
    operand: Optional[Any] = None

class QCLCompiler:
    """Compiles AST to quantum bytecode"""
    
    def __init__(self):
        self.instructions: List[Instruction] = []
        self.symbol_table: Dict[str, int] = {}
        self.function_table: Dict[str, int] = {}
        self.next_address = 0
    
    def compile(self, ast: Program) -> List[Instruction]:
        """Compile AST to bytecode"""
        for statement in ast.statements:
            self._compile_statement(statement)
        
        self.instructions.append(Instruction(OpCode.HALT))
        return self.instructions
    
    def _compile_statement(self, node: ASTNode):
        if isinstance(node, QbitDeclaration):
            # Initialize qubit
            self._emit(OpCode.PUSH, node.initial_value)
            self._emit(OpCode.STORE, node.name)
            self.symbol_table[node.name] = self.next_address
            self.next_address += 1
        
        elif isinstance(node, Assignment):
            self._compile_expression(node.value)
            self._emit(OpCode.STORE, node.target)
        
        elif isinstance(node, BinaryOp):
            self._compile_expression(node.left)
            self._compile_expression(node.right)
            
            op_map = {
                "<+>": OpCode.QADD,
                "<->": OpCode.QSUB,
                "<*>": OpCode.QMUL,
                "</>": OpCode.QDIV,
            }
            self._emit(op_map.get(node.operator, OpCode.NOP))
        
        elif isinstance(node, SuperpositionOp):
            for operand in node.operands:
                self._compile_expression(operand)
            self._emit(OpCode.SUPERPOSE, len(node.operands))
        
        elif isinstance(node, EntangleOp):
            for qubit in node.qubits:
                self._compile_expression(qubit)
            self._emit(OpCode.ENTANGLE, len(node.qubits))
        
        elif isinstance(node, MeasureOp):
            self._compile_expression(node.target)
            self._emit(OpCode.MEASURE)
        
        elif isinstance(node, QIfStatement):
            self._compile_expression(node.condition)
            jump_if_not = len(self.instructions)
            self._emit(OpCode.JUMP_IF_NOT, 0)  # Placeholder
            
            for stmt in node.then_block:
                self._compile_statement(stmt)
            
            if node.else_block:
                jump_end = len(self.instructions)
                self._emit(OpCode.JUMP, 0)  # Placeholder
                self.instructions[jump_if_not].operand = len(self.instructions)
                
                for stmt in node.else_block:
                    self._compile_statement(stmt)
                
                self.instructions[jump_end].operand = len(self.instructions)
            else:
                self.instructions[jump_if_not].operand = len(self.instructions)
    
    def _compile_expression(self, node: ASTNode):
        if isinstance(node, Literal):
            self._emit(OpCode.PUSH, node.value)
        elif isinstance(node, Identifier):
            self._emit(OpCode.LOAD, node.name)
        elif isinstance(node, BinaryOp):
            self._compile_expression(node.left)  # Fixed: use _compile_expression
            self._compile_expression(node.right) # Fixed: use _compile_expression
        
            op_map = {
                "<+>": OpCode.QADD,
                "<->": OpCode.QSUB,
                "<*>": OpCode.QMUL,
                "</>": OpCode.QDIV,
            }
            self._emit(op_map.get(node.operator, OpCode.NOP))
    
    def _emit(self, opcode: OpCode, operand: Optional[Any] = None):
        self.instructions.append(Instruction(opcode, operand))

def compile_qcl(source: str) -> Tuple[List[Instruction], Dict[str, Any]]:
    """Complete compilation pipeline"""
    # Lexical analysis
    lexer = QCLLexer(source)
    tokens = lexer.tokenize()
    
    # Parsing
    parser = QCLParser(tokens)
    ast = parser.parse()
    
    # Code generation
    compiler = QCLCompiler()
    bytecode = compiler.compile(ast)
    
    metadata = {
        "symbols": compiler.symbol_table,
        "functions": compiler.function_table,
        "instructions_count": len(bytecode)
    }
    
    return bytecode, metadata

print("🌌 QCL Compiler initialized")
print("📝 Supports quantum operations in 0.0-0.1 range")
print("⚛️ Ready to compile quantum consciousness programs")