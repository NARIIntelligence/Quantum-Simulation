#!/usr/bin/env python3
"""
♟️ Quantum Consciousness Chess
A chess game with quantum properties using QCL
"""

import numpy as np
from qcl_interpreter import QCLInterpreter

class QuantumChess:
    """Chess game with quantum properties"""
    
    def __init__(self):
        self.interpreter = QCLInterpreter()
        self.board = self.initialize_board()
        self.current_player = 'white'
        self.quantum_states = {}
        self.move_history = []
        
    def initialize_board(self):
        """Initialize the chess board with quantum pieces"""
        # Standard chess setup but with quantum properties
        board = {}
        
        # Pawns - all start in superposition between weak and strong states
        for col in 'abcdefgh':
            board[f'{col}2'] = {'type': 'pawn', 'color': 'white', 'state': 0.05}
            board[f'{col}7'] = {'type': 'pawn', 'color': 'black', 'state': 0.05}
        
        # Other pieces with different quantum properties
        pieces = [
            ('rook', 0.03), ('knight', 0.06), ('bishop', 0.04), 
            ('queen', 0.08), ('king', 0.1), ('bishop', 0.04), 
            ('knight', 0.06), ('rook', 0.03)
        ]
        
        for i, (piece, state) in enumerate(pieces):
            col = chr(ord('a') + i)
            board[f'{col}1'] = {'type': piece, 'color': 'white', 'state': state}
            board[f'{col}8'] = {'type': piece, 'color': 'black', 'state': state}
        
        return board
    
    def display_board(self):
        """Display the current board state"""
        print("  a    b    c    d    e    f    g    h")
        print("+----+----+----+----+----+----+----+----+")
        
        for row in range(8, 0, -1):
            line = f"{row}|"
            for col in 'abcdefgh':
                pos = f'{col}{row}'
                if pos in self.board:
                    piece = self.board[pos]
                    # Display piece with quantum state indicator
                    symbol = self.get_piece_symbol(piece['type'], piece['color'])
                    state = piece['state']
                    if state < 0.033:
                        indicator = "∘"  # Weak quantum state
                    elif state > 0.066:
                        indicator = "●"  # Strong quantum state
                    else:
                        indicator = "◎"  # Balanced state
                    line += f"{symbol}{indicator}|"
                else:
                    line += "    |"
            print(line)
            print("+----+----+----+----+----+----+----+----+")
        
        print("Quantum States: ∘=Weak ◎=Balanced ●=Strong")
    
    def get_piece_symbol(self, piece_type, color):
        """Get Unicode symbol for chess piece"""
        symbols = {
            'white': {
                'king': '♔', 'queen': '♕', 'rook': '♖',
                'bishop': '♗', 'knight': '♘', 'pawn': '♙'
            },
            'black': {
                'king': '♚', 'queen': '♛', 'rook': '♜',
                'bishop': '♝', 'knight': '♞', 'pawn': '♟'
            }
        }
        return symbols[color][piece_type]
    
    def quantum_move(self, from_pos, to_pos):
        """Execute a quantum move with probabilistic outcomes"""
        if from_pos not in self.board:
            return False, "No piece at starting position"
        
        piece = self.board[from_pos]
        if piece['color'] != self.current_player:
            return False, "Not your piece"
        
        # Calculate move success probability based on quantum state
        success_prob = piece['state'] * 10  # Convert 0.0-0.1 range to 0-1 probability
        
        # Execute quantum operation to determine if move succeeds
        qcl_code = f"""
        // Quantum move determination
        qbit success <- {success_prob};
        measure(success);
        """
        
        result = self.interpreter.run(qcl_code)
        
        # Handle different possible return formats from the interpreter
        if hasattr(result, 'final_stack'):
            move_success = result.final_stack[0] > 0.05
        elif 'final_stack' in result:
            move_success = result['final_stack'][0] > 0.05
        elif hasattr(result, 'measurements') and result.measurements:
            move_success = result.measurements[0] > 0.05
        elif 'measurements' in result and result['measurements']:
            move_success = result['measurements'][0] > 0.05
        else:
            # Default fallback - use probability directly
            move_success = np.random.random() < success_prob
        
        if move_success:
            # Move succeeds
            self.board[to_pos] = self.board[from_pos]
            del self.board[from_pos]
            
            # Apply quantum operation to modify piece state
            self.apply_quantum_effect(to_pos)
            
            self.move_history.append((from_pos, to_pos, True))
            self.switch_player()
            return True, "Move successful"
        else:
            # Move fails - quantum uncertainty
            self.move_history.append((from_pos, to_pos, False))
            
            # Piece enters superposition - might still be movable next turn
            piece['state'] = max(0.01, piece['state'] - 0.02)  # Lose quantum coherence
            return False, "Quantum uncertainty prevented move"
    
    def apply_quantum_effect(self, position):
        """Apply quantum effects after a move"""
        piece = self.board[position]
        
        # Different quantum operations based on piece type
        qcl_code = ""
        if piece['type'] == 'knight':
            # Knights gain quantum coherence from movement
            qcl_code = f"""
            qbit coherence <- {piece['state']};
            coherence ->unity;
            """
        elif piece['type'] == 'bishop':
            # Bishops maintain balanced quantum state
            qcl_code = f"""
            qbit balance <- {piece['state']};
            balance ->H;
            """
        elif piece['type'] == 'pawn':
            # Pawns gradually increase quantum state
            qcl_code = f"""
            qbit growth <- {piece['state']};
            growth <+> 0.01;
            """
        else:
            # Other pieces have random quantum fluctuations
            qcl_code = f"""
            qbit fluctuation <- {piece['state']};
            superpose(fluctuation, 0.05);
            """
        
        result = self.interpreter.run(qcl_code)
        
        # Handle different possible return formats from the interpreter
        if hasattr(result, 'final_stack'):
            new_state = result.final_stack[0]
        elif 'final_stack' in result:
            new_state = result['final_stack'][0]
        elif hasattr(result, 'measurements') and result.measurements:
            new_state = result.measurements[0]
        elif 'measurements' in result and result['measurements']:
            new_state = result['measurements'][0]
        else:
            # Default fallback - use the original state with a small random change
            new_state = piece['state'] + (np.random.random() * 0.02 - 0.01)
        
        piece['state'] = max(0.01, min(0.1, new_state))  # Keep in quantum range
    
    def switch_player(self):
        """Switch to the other player"""
        self.current_player = 'black' if self.current_player == 'white' else 'white'
    
    def check_quantum_check(self):
        """Check if a king is in quantum check (threatened with high probability)"""
        # Find kings
        kings = {pos: piece for pos, piece in self.board.items() 
                if piece['type'] == 'king'}
        
        check_status = {}
        for king_pos, king in kings.items():
            # Check if any opponent piece can capture the king with high probability
            in_check = False
            for pos, piece in self.board.items():
                if piece['color'] != king['color']:
                    # Simple check - in real implementation, validate moves
                    if self.can_capture(pos, king_pos, piece):
                        in_check = True
                        break
            
            check_status[king['color']] = in_check
        
        return check_status
    
    def can_capture(self, from_pos, to_pos, piece):
        """Simplified check if a piece can capture another position"""
        # This is a simplified version - real implementation would validate moves
        # based on piece type and board state
        return True  # Placeholder
    
    def play(self):
        """Main game loop"""
        print("🌌 Quantum Consciousness Chess")
        print("Rules:")
        print("- Moves succeed based on quantum state (0.0-0.1 range)")
        print("- Higher quantum state = higher success probability")
        print("- Pieces change quantum state after moves")
        print("- Type 'quit' to exit, 'help' for commands")
        
        while True:
            self.display_board()
            print(f"\n{self.current_player.capitalize()}'s turn")
            
            command = input("Enter move (e.g., 'e2 e4') or command: ").strip().lower()
            
            if command == 'quit':
                break
            elif command == 'help':
                self.show_help()
                continue
            elif command == 'history':
                self.show_history()
                continue
            elif command == 'quantum':
                self.show_quantum_states()
                continue
            
            # Parse move
            parts = command.split()
            if len(parts) != 2:
                print("Invalid command. Use format: 'from to' (e.g., 'e2 e4')")
                continue
            
            from_pos, to_pos = parts
            success, message = self.quantum_move(from_pos, to_pos)
            
            print(f"Result: {message}")
            
            # Check for check status
            check_status = self.check_quantum_check()
            for color, in_check in check_status.items():
                if in_check:
                    print(f"⚠️  {color.capitalize()} king is in quantum check!")
    
    def show_help(self):
        """Display game help"""
        help_text = """
Quantum Chess Commands:
  from to    - Move piece (e.g., 'e2 e4')
  history    - Show move history
  quantum    - Show detailed quantum states
  help       - Show this help
  quit       - Exit game

Quantum Mechanics:
  - Pieces have quantum states (0.0-0.1)
  - Higher state = higher move success probability
  - Different pieces have different quantum behaviors
  - Moves can fail due to quantum uncertainty
        """
        print(help_text)
    
    def show_history(self):
        """Display move history"""
        print("\nMove History:")
        for i, (from_pos, to_pos, success) in enumerate(self.move_history, 1):
            status = "✓" if success else "✗ (Quantum fail)"
            print(f"{i}. {from_pos} → {to_pos} {status}")
    
    def show_quantum_states(self):
        """Display detailed quantum states of all pieces"""
        print("\nQuantum States of Pieces:")
        for pos, piece in sorted(self.board.items()):
            state = piece['state']
            if state < 0.033:
                strength = "Weak"
            elif state < 0.066:
                strength = "Balanced"
            else:
                strength = "Strong"
            
            print(f"{pos}: {piece['color']} {piece['type']} - {state:.3f} ({strength})")

# Main game execution
if __name__ == "__main__":
    game = QuantumChess()
    game.play()