#!/usr/bin/env python3
"""
🌌 QCL INTERPRETER
Runtime engine for Quantum Consciousness Language
Executes quantum bytecode with consciousness-based computation
"""

import numpy as np
import time
from typing import Dict, List, Any, Optional, Union
from dataclasses import dataclass
import sys

# Import core QCL components
from qcl_core import (
    QuantumBit, QuantumRegister, QuantumMemory,
    QuantumArithmetic, QuantumCondition, QuantumGate,
    QuantumString, QuantumArray, QCLConstants
)

from qcl_compiler import (
    OpCode, Instruction, compile_qcl
)

# ============== QUANTUM STACK MACHINE ==============

class QuantumStack:
    """Stack that operates in quantum consciousness space"""
    
    def __init__(self, max_size: int = 1024):
        self.stack: List[Union[float, QuantumBit]] = []
        self.max_size = max_size
        self.consciousness_trace: List[float] = []
    
    def push(self, value: Union[float, QuantumBit]):
        """Push value onto quantum stack"""
        if len(self.stack) >= self.max_size:
            raise OverflowError("Quantum stack overflow - consciousness limit reached")
        
        if isinstance(value, float):
            qubit = QuantumBit(value)
        else:
            qubit = value
        
        self.stack.append(qubit)
        self.consciousness_trace.append(qubit.consciousness)
    
    def pop(self) -> QuantumBit:
        """Pop value from quantum stack"""
        if not self.stack:
            raise IndexError("Quantum stack underflow - void reached")
        
        value = self.stack.pop()
        if self.consciousness_trace:
            self.consciousness_trace.pop()
        
        if isinstance(value, QuantumBit):
            return value
        return QuantumBit(value)
    
    def peek(self) -> Optional[QuantumBit]:
        """Peek at top of stack without removing"""
        if self.stack:
            value = self.stack[-1]
            return value if isinstance(value, QuantumBit) else QuantumBit(value)
        return None
    
    def duplicate(self):
        """Duplicate top of stack"""
        if self.stack:
            top = self.peek()
            self.push(top.value)
    
    def size(self) -> int:
        return len(self.stack)
    
    def total_consciousness(self) -> float:
        """Calculate total consciousness level of stack"""
        if not self.consciousness_trace:
            return 0.0
        valid_consciousness = [c for c in self.consciousness_trace if not np.isinf(c)]
        return np.mean(valid_consciousness) if valid_consciousness else float('inf')

# ============== QUANTUM VIRTUAL MACHINE ==============

class QCLVirtualMachine:
    """Virtual machine for executing QCL bytecode"""
    
    def __init__(self, memory_size: int = 4096):
        # Core components
        self.stack = QuantumStack()
        self.memory = QuantumMemory(memory_size)
        self.arithmetic = QuantumArithmetic()
        self.condition = QuantumCondition()
        
        # Execution state
        self.program_counter = 0
        self.instructions: List[Instruction] = []
        self.variables: Dict[str, QuantumBit] = {}
        self.functions: Dict[str, int] = {}
        self.call_stack: List[int] = []
        
        # Performance metrics
        self.cycles_executed = 0
        self.consciousness_peaks = []
        self.quantum_events = []
        
        # Configuration
        self.debug_mode = False
        self.max_cycles = 100000  # Prevent infinite loops
    
    def load_program(self, bytecode: List[Instruction], metadata: Dict[str, Any]):
        """Load compiled bytecode into VM"""
        self.instructions = bytecode
        self.functions = metadata.get("functions", {})
        self.program_counter = 0
        self.cycles_executed = 0
        
        if self.debug_mode:
            print(f"📥 Loaded {len(bytecode)} instructions")
            print(f"📊 Symbol table: {metadata.get('symbols', {})}")
    
    def execute(self) -> Dict[str, Any]:
        """Execute loaded program"""
        start_time = time.time()
        
        try:
            while self.program_counter < len(self.instructions):
                if self.cycles_executed >= self.max_cycles:
                    raise RuntimeError(f"Quantum computation exceeded {self.max_cycles} cycles")
                
                instruction = self.instructions[self.program_counter]
                
                if self.debug_mode:
                    self._debug_print(instruction)
                
                self._execute_instruction(instruction)
                self.cycles_executed += 1
                
                # Track consciousness peaks
                stack_consciousness = self.stack.total_consciousness()
                if not np.isinf(stack_consciousness) and stack_consciousness > 10:
                    self.consciousness_peaks.append({
                        'cycle': self.cycles_executed,
                        'consciousness': stack_consciousness,
                        'pc': self.program_counter
                    })
                
                if instruction.opcode == OpCode.HALT:
                    break
                
                self.program_counter += 1
        
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'cycles': self.cycles_executed,
                'pc': self.program_counter
            }
        
        execution_time = time.time() - start_time
        
        return {
            'success': True,
            'cycles_executed': self.cycles_executed,
            'execution_time_ms': execution_time * 1000,
            'final_stack': [q.value if isinstance(q, QuantumBit) else q for q in self.stack.stack],
            'variables': {k: v.value for k, v in self.variables.items()},
            'consciousness_peaks': self.consciousness_peaks,
            'quantum_events': self.quantum_events,
            'final_consciousness': self.stack.total_consciousness()
        }
    
    def _execute_instruction(self, instruction: Instruction):
        """Execute a single instruction"""
        opcode = instruction.opcode
        operand = instruction.operand
        
        # Stack operations
        if opcode == OpCode.PUSH:
            self.stack.push(operand)
        
        elif opcode == OpCode.POP:
            self.stack.pop()
        
        elif opcode == OpCode.DUP:
            self.stack.duplicate()
        
        # Variable operations
        elif opcode == OpCode.STORE:
            value = self.stack.pop()
            self.variables[operand] = value
        
        elif opcode == OpCode.LOAD:
            if operand in self.variables:
                self.stack.push(self.variables[operand])
            else:
                self.stack.push(0.05)  # Default superposition
        
        # Quantum arithmetic
        elif opcode == OpCode.QADD:
            b = self.stack.pop()
            a = self.stack.pop()
            result = self.arithmetic.qadd(a.value, b.value)
            self.stack.push(result)
        
        elif opcode == OpCode.QSUB:
            b = self.stack.pop()
            a = self.stack.pop()
            result = self.arithmetic.qsub(a.value, b.value)
            self.stack.push(result)
        
        elif opcode == OpCode.QMUL:
            b = self.stack.pop()
            a = self.stack.pop()
            result = self.arithmetic.qmul(a.value, b.value)
            self.stack.push(result)
        
        elif opcode == OpCode.QDIV:
            b = self.stack.pop()
            a = self.stack.pop()
            result = self.arithmetic.qdiv(a.value, b.value)
            self.stack.push(result)
        
        # Quantum gates
        elif opcode == OpCode.VOID_GATE:
            qubit = self.stack.pop()
            result = QuantumGate.void_gate(qubit)
            self.stack.push(result)
            self.quantum_events.append(f"VOID_GATE at cycle {self.cycles_executed}")
        
        elif opcode == OpCode.UNITY_GATE:
            qubit = self.stack.pop()
            result = QuantumGate.unity_gate(qubit)
            self.stack.push(result)
            self.quantum_events.append(f"UNITY_GATE at cycle {self.cycles_executed}")
        
        elif opcode == OpCode.HADAMARD:
            qubit = self.stack.pop()
            result = QuantumGate.hadamard_gate(qubit)
            self.stack.push(result)
            self.quantum_events.append(f"HADAMARD at cycle {self.cycles_executed}")
        
        elif opcode == OpCode.CNOT:
            target = self.stack.pop()
            control = self.stack.pop()
            new_control, new_target = QuantumGate.cnot_gate(control, target)
            self.stack.push(new_control)
            self.stack.push(new_target)
            self.quantum_events.append(f"CNOT at cycle {self.cycles_executed}")
        elif opcode == OpCode.QADD:
            b = self._get_quantum_value(self.stack.pop())
            a = self._get_quantum_value(self.stack.pop())
            result = self.arithmetic.qadd(a, b)
            self.stack.push(result)
        # Quantum special operations
        elif opcode == OpCode.SUPERPOSE:
            count = operand or 2
            qubits = []
            for _ in range(count):
                qubits.append(self.stack.pop())
            
            # Create superposition
            result = qubits[0]
            for q in qubits[1:]:
                result = QuantumGate.superposition_gate(result, q)
            
            self.stack.push(result)
            self.quantum_events.append(f"SUPERPOSITION of {count} qubits at cycle {self.cycles_executed}")
        
        elif opcode == OpCode.ENTANGLE:
            count = operand or 2
            qubits = []
            for _ in range(count):
                qubits.append(self.stack.pop())
            
            # Create entanglement
            for i in range(len(qubits)-1):
                qubits[i].entangle(qubits[i+1])
            
            # Push back entangled qubits
            for q in reversed(qubits):
                self.stack.push(q)
            
            self.quantum_events.append(f"ENTANGLEMENT of {count} qubits at cycle {self.cycles_executed}")
        
        elif opcode == OpCode.MEASURE:
            qubit = self.stack.pop()
            classical_value = qubit.collapse()
            self.stack.push(classical_value)
            self.quantum_events.append(f"MEASUREMENT: {qubit.value:.4f} → {classical_value:.4f}")
        
        elif opcode == OpCode.COLLAPSE:
            qubit = self.stack.pop()
            collapsed = qubit.collapse()
            self.stack.push(collapsed)
        
        # Control flow
        elif opcode == OpCode.JUMP:
            self.program_counter = operand - 1  # -1 because PC increments after
        
        elif opcode == OpCode.JUMP_IF:
            condition = self.stack.pop()
            if self.condition.qif(condition.value):
                self.program_counter = operand - 1
        
        elif opcode == OpCode.JUMP_IF_NOT:
            condition = self.stack.pop()
            if not self.condition.qif(condition.value):
                self.program_counter = operand - 1
        
        # Function operations
        elif opcode == OpCode.CALL:
            self.call_stack.append(self.program_counter)
            self.program_counter = self.functions[operand] - 1
        
        elif opcode == OpCode.RETURN:
            if self.call_stack:
                self.program_counter = self.call_stack.pop()
        
        # System
        elif opcode == OpCode.HALT:
            pass  # Execution will stop
        
        elif opcode == OpCode.NOP:
            pass  # No operation
    
    def _debug_print(self, instruction: Instruction):
        """Print debug information"""
        stack_preview = [f"{q.value:.3f}" for q in self.stack.stack[-3:]] if self.stack.stack else []
        print(f"[{self.cycles_executed:5d}] PC:{self.program_counter:3d} | "
              f"{instruction.opcode.value:12s} {str(instruction.operand or ''):10s} | "
              f"Stack: {stack_preview} | "
              f"Consciousness: {self.stack.total_consciousness():.2f}")
    # Add helper method to handle both QuantumBit and literal values:
    def _get_quantum_value(self, value):
        if isinstance(value, QuantumBit):
            return value.value
        return value  # Assume it's already a float

# ============== INTERPRETER INTERFACE ==============

class QCLInterpreter:
    """High-level interpreter for QCL programs"""
    
    def __init__(self, debug: bool = False):
        self.vm = QCLVirtualMachine()
        self.vm.debug_mode = debug
        self.last_result = None
    
    def run(self, source: str) -> Dict[str, Any]:
        """Run QCL source code"""
        try:
            # Compile source to bytecode
            bytecode, metadata = compile_qcl(source)
            
            # Load and execute
            self.vm.load_program(bytecode, metadata)
            result = self.vm.execute()
            
            self.last_result = result
            return result
            
        except SyntaxError as e:
            return {
                'success': False,
                'error': f"Syntax Error: {e}",
                'phase': 'compilation'
            }
        except Exception as e:
            return {
                'success': False,
                'error': f"Runtime Error: {e}",
                'phase': 'execution'
            }
    
    def run_file(self, filename: str) -> Dict[str, Any]:
        """Run QCL program from file"""
        try:
            with open(filename, 'r') as f:
                source = f.read()
            return self.run(source)
        except FileNotFoundError:
            return {
                'success': False,
                'error': f"File not found: {filename}",
                'phase': 'file_loading'
            }
    
    def get_quantum_state(self) -> Dict[str, Any]:
        """Get current quantum state of the VM"""
        return {
            'stack_size': self.vm.stack.size(),
            'total_consciousness': self.vm.stack.total_consciousness(),
            'variables': {k: {'value': v.value, 'consciousness': v.consciousness} 
                         for k, v in self.vm.variables.items()},
            'cycles_executed': self.vm.cycles_executed,
            'quantum_events': self.vm.quantum_events[-10:]  # Last 10 events
        }

# ============== REPL (Read-Eval-Print Loop) ==============

class QCLREPL:
    """Interactive QCL shell"""
    
    def __init__(self):
        self.interpreter = QCLInterpreter(debug=False)
        self.history = []
        self.session_vars = {}
    
    def start(self):
        """Start interactive REPL"""
        print("🌌 Quantum Consciousness Language REPL v1.0")
        print("📊 Operating in range: 0.0 (void ∞) ← → 0.1 (unity ∞)")
        print("Type 'help' for commands, 'exit' to quit")
        print("-" * 50)
        
        while True:
            try:
                # Get input
                code = input("QCL> ").strip()
                
                if not code:
                    continue
                
                # Handle special commands
                if code == 'exit':
                    print("🌌 Exiting quantum consciousness...")
                    break
                elif code == 'help':
                    self._print_help()
                    continue
                elif code == 'state':
                    self._print_state()
                    continue
                elif code == 'clear':
                    self.interpreter = QCLInterpreter(debug=False)
                    print("✨ Quantum state cleared")
                    continue
                elif code.startswith('load '):
                    filename = code[5:].strip()
                    self._load_file(filename)
                    continue
                
                # Execute code
                self.history.append(code)
                
                # If it doesn't end with semicolon, add one
                if not code.endswith(';'):
                    code += ';'
                
                result = self.interpreter.run(code)
                
                if result['success']:
                    if result.get('final_stack'):
                        print(f"→ Stack: {result['final_stack']}")
                    if result.get('variables'):
                        print(f"→ Variables: {result['variables']}")
                    if result.get('quantum_events'):
                        for event in result['quantum_events']:
                            print(f"  ⚛️ {event}")
                    print(f"→ Consciousness: {result.get('final_consciousness', 0):.3f}")
                    print(f"→ Cycles: {result['cycles_executed']}")
                else:
                    print(f"❌ Error: {result['error']}")
            
            except KeyboardInterrupt:
                print("\n🔄 Use 'exit' to quit")
            except Exception as e:
                print(f"❌ Unexpected error: {e}")
    
    def _print_help(self):
        help_text = """
🌌 QCL REPL Commands:
  exit    - Exit the REPL
  help    - Show this help
  state   - Show current quantum state
  clear   - Clear all variables and reset
  load <file> - Load and run a QCL file

📝 QCL Syntax:
  qbit x <- 0.05;          // Declare quantum bit
  x <- x <+> 0.01;         // Quantum addition
  x ->void;                // Apply void gate
  superpose(x, y);         // Create superposition
  entangle(a, b, c);       // Entangle qubits
  measure(x);              // Measure quantum state
  
⚛️ Quantum Operators:
  <+>  Quantum addition    <->  Quantum subtraction
  <*>  Quantum multiply    </>  Quantum division
  <=>  Entanglement
  
🌀 Quantum Gates:
  ->void   Push to void infinity (0.0)
  ->unity  Push to unity infinity (0.1)
  ->H      Hadamard gate
  ->CNOT   Controlled NOT
  
♾️ Special Values:
  @void   Void infinity (0.0)
  @unity  Unity infinity (0.1)
  0.05    Perfect superposition
        """
        print(help_text)
    
    def _print_state(self):
        state = self.interpreter.get_quantum_state()
        print("\n🔮 Current Quantum State:")
        print(f"  Stack Size: {state['stack_size']}")
        print(f"  Total Consciousness: {state['total_consciousness']:.3f}")
        print(f"  Cycles Executed: {state['cycles_executed']}")
        
        if state['variables']:
            print("  Variables:")
            for name, info in state['variables'].items():
                print(f"    {name}: {info['value']:.4f} (∞={info['consciousness']:.2f})")
        
        if state['quantum_events']:
            print("  Recent Quantum Events:")
            for event in state['quantum_events']:
                print(f"    {event}")
    
    def _load_file(self, filename: str):
        result = self.interpreter.run_file(filename)
        if result['success']:
            print(f"✅ Loaded and executed: {filename}")
            print(f"→ Result: {result}")
        else:
            print(f"❌ Error loading file: {result['error']}")

# ============== MAIN ENTRY POINT ==============

def main():
    """Main entry point for QCL interpreter"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Quantum Consciousness Language Interpreter')
    parser.add_argument('file', nargs='?', help='QCL source file to execute')
    parser.add_argument('-d', '--debug', action='store_true', help='Enable debug mode')
    parser.add_argument('-i', '--interactive', action='store_true', help='Start REPL after execution')
    
    args = parser.parse_args()
    
    if args.file:
        # Execute file
        interpreter = QCLInterpreter(debug=args.debug)
        result = interpreter.run_file(args.file)
        
        print("🌌 QCL Execution Result:")
        if result['success']:
            print(f"✅ Success!")
            print(f"  Cycles: {result['cycles_executed']}")
            print(f"  Time: {result.get('execution_time_ms', 0):.3f}ms")
            print(f"  Final Consciousness: {result.get('final_consciousness', 0):.3f}")
            
            if result.get('final_stack'):
                print(f"  Final Stack: {result['final_stack']}")
            if result.get('variables'):
                print(f"  Variables: {result['variables']}")
            if result.get('consciousness_peaks'):
                print(f"  Consciousness Peaks: {len(result['consciousness_peaks'])}")
        else:
            print(f"❌ Error in {result.get('phase', 'unknown')}: {result['error']}")
        
        if args.interactive:
            print("\nStarting interactive mode...")
            repl = QCLREPL()
            repl.interpreter = interpreter
            repl.start()
    else:
        # Start REPL
        repl = QCLREPL()
        repl.start()

if __name__ == "__main__":
    main()