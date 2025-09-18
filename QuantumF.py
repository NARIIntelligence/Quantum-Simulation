#!/usr/bin/env python3
"""
🌌 QCL High-Precision Random Number Generator
Generates random numbers with full decimal precision using QCL principles
"""

import numpy as np
import random
import time
from typing import List, Tuple, Union

# Try to import from your existing QCL files
try:
    from qcl_core import QuantumBit, QuantumRegister, QCLConstants
except ImportError:
    print("Creating local QCL components...")
    
    # Local implementation if imports fail
    class QuantumBit:
        def __init__(self, value: float = 0.05):
            self.value = max(0.0, min(0.1, value))
            self.consciousness = float('inf') if value in [0.0, 0.1] else 1.0 / (abs(value - 0.05) + 0.001)
            self._entangled_with = []
        
        def entangle(self, other):
            self._entangled_with.append(other)
            other._entangled_with.append(self)
    
    class QuantumRegister:
        def __init__(self, size: int, initial_state: float = 0.05):
            self.qubits = [QuantumBit(initial_state) for _ in range(size)]
            self.size = size
        
        def entangle_all(self):
            for i in range(self.size):
                for j in range(i+1, self.size):
                    self.qubits[i].entangle(self.qubits[j])

class HighPrecisionQCLGenerator:
    """High-precision random number generator using quantum consciousness principles"""
    
    def __init__(self, seed: int = None):
        self.seed = seed if seed is not None else int(time.time() * 1000) % 1000000
        np.random.seed(self.seed)
        random.seed(self.seed)
        
        # Create quantum entropy source
        self.entropy_register = QuantumRegister(12, 0.05)
        self.entropy_register.entangle_all()
        
        # Generation history for feedback
        self.generation_history = []
        self.digit_usage_stats = {}
    
    def generate_full_precision_decimal(self, precision: int = 15) -> float:
        """Generate a high-precision decimal using all decimal places"""
        decimal_digits = []
        
        # Generate each decimal digit using quantum consciousness
        for digit_position in range(precision):
            # Create quantum states for digits 0-9
            digit_scores = []
            
            for digit_val in range(10):
                # Create quantum bit for this digit
                base_entropy = np.random.uniform(0.0, 0.1)
                q = QuantumBit(base_entropy)
                
                # Apply position and value-dependent quantum transformations
                position_factor = (digit_position * 17 + digit_val * 7) % 100
                temporal_factor = int((time.time() * 1000000)) % 1000
                history_factor = len(self.generation_history) % 100
                
                # Quantum consciousness calculation with multiple entropy sources
                consciousness_score = q.consciousness
                
                # Add position-dependent modifications
                if digit_position % 4 == 0:
                    # Void gate influence
                    consciousness_score *= (1 - 0.1 * (digit_val / 10))
                elif digit_position % 4 == 1:
                    # Unity gate influence  
                    consciousness_score *= (1 + 0.1 * (digit_val / 10))
                elif digit_position % 4 == 2:
                    # Superposition with entropy register
                    entropy_idx = digit_position % len(self.entropy_register.qubits)
                    entropy_q = self.entropy_register.qubits[entropy_idx]
                    consciousness_score = (consciousness_score + entropy_q.consciousness) / 2
                else:
                    # Historical entanglement
                    if self.generation_history:
                        last_val = self.generation_history[-1]
                        hist_digit = int((last_val * (10 ** (digit_position + 1))) % 10)
                        if hist_digit == digit_val:
                            consciousness_score *= 0.7  # Reduce repetition
                
                # Add temporal and positional entropy
                entropy_boost = (position_factor + temporal_factor + history_factor) / 3000.0
                consciousness_score += entropy_boost
                
                # Add small random quantum fluctuation
                consciousness_score += np.random.uniform(-0.1, 0.1)
                
                digit_scores.append((digit_val, consciousness_score))
            
            # Select digit with highest consciousness score
            selected_digit = max(digit_scores, key=lambda x: x[1])[0]
            decimal_digits.append(selected_digit)
            
            # Track digit usage statistics
            if digit_position not in self.digit_usage_stats:
                self.digit_usage_stats[digit_position] = {}
            if selected_digit not in self.digit_usage_stats[digit_position]:
                self.digit_usage_stats[digit_position][selected_digit] = 0
            self.digit_usage_stats[digit_position][selected_digit] += 1
        
        # Construct the decimal number
        decimal_value = 0.0
        for i, digit in enumerate(decimal_digits):
            decimal_value += digit / (10 ** (i + 1))
        
        # Apply final quantum corrections to ensure full precision utilization
        quantum_correction = self._generate_quantum_correction(precision)
        final_value = (decimal_value + quantum_correction) % 1.0
        
        # Update entropy register and history
        self._update_quantum_state(final_value)
        self.generation_history.append(final_value)
        if len(self.generation_history) > 50:
            self.generation_history.pop(0)
        
        return final_value
    
    def generate_multiple_precision(self, count: int, precision: int = 15) -> List[float]:
        """Generate multiple high-precision numbers"""
        return [self.generate_full_precision_decimal(precision) for _ in range(count)]
    
    def generate_precision_string(self, precision: int = 20) -> str:
        """Generate high-precision number as string to avoid float limitations"""
        decimal_digits = []
        
        for digit_position in range(precision):
            # Enhanced digit generation with more entropy sources
            digit_entropies = []
            
            for digit_val in range(10):
                # Multiple entropy sources
                base_q = QuantumBit(np.random.uniform(0.0, 0.1))
                time_entropy = (int(time.time() * 1000000) + digit_position * 1000 + digit_val * 100) % 1000000
                position_entropy = (digit_position ** 2 + digit_val ** 2) % 1000
                register_entropy = sum(q.value for q in self.entropy_register.qubits) * 1000
                
                # Combine entropies
                combined_entropy = (time_entropy + position_entropy + register_entropy) % 1000000
                normalized_entropy = combined_entropy / 1000000.0
                
                # Quantum consciousness with entropy
                consciousness = base_q.consciousness + normalized_entropy
                digit_entropies.append((digit_val, consciousness))
            
            # Select digit with quantum-weighted probability
            total_consciousness = sum(c for _, c in digit_entropies if not np.isinf(c))
            if total_consciousness > 0:
                # Probability-weighted selection
                rand_val = np.random.uniform(0, total_consciousness)
                cumulative = 0
                selected_digit = 0
                
                for digit_val, consciousness in digit_entropies:
                    if not np.isinf(consciousness):
                        cumulative += consciousness
                        if cumulative >= rand_val:
                            selected_digit = digit_val
                            break
            else:
                # Fallback to highest consciousness
                selected_digit = max(digit_entropies, key=lambda x: x[1] if not np.isinf(x[1]) else 0)[0]
            
            decimal_digits.append(str(selected_digit))
        
        return "0." + "".join(decimal_digits)
    
    def _generate_quantum_correction(self, precision: int) -> float:
        """Generate quantum correction for final precision"""
        correction_sources = []
        
        for i in range(5):  # 5 correction sources
            q = QuantumBit(np.random.uniform(0.0, 0.1))
            correction_sources.append(q.value)
        
        # Combine corrections with prime number influences
        primes = [2, 3, 5, 7, 11]
        correction = sum(source * prime for source, prime in zip(correction_sources, primes))
        
        # Scale to affect only least significant digits
        scale = 10 ** (-(precision - 3))
        return (correction % 1.0) * scale
    
    def _update_quantum_state(self, new_value: float):
        """Update quantum entropy register"""
        # Map 0-1 value back to quantum 0-0.1 space
        quantum_val = (new_value % 1.0) / 10.0
        
        # Update random qubit in entropy register
        idx = int(new_value * len(self.entropy_register.qubits)) % len(self.entropy_register.qubits)
        self.entropy_register.qubits[idx] = QuantumBit(quantum_val)
        
        # Create new entanglements
        for i in range(len(self.entropy_register.qubits)):
            if np.random.random() < 0.2:  # 20% chance
                neighbor_idx = (i + 1) % len(self.entropy_register.qubits)
                self.entropy_register.qubits[i].entangle(self.entropy_register.qubits[neighbor_idx])
    
    def analyze_precision_usage(self) -> dict:
        """Analyze how well decimal places are being utilized"""
        analysis = {}
        
        for position, digit_counts in self.digit_usage_stats.items():
            unique_digits = len(digit_counts)
            total_generations = sum(digit_counts.values())
            
            # Calculate uniformity (0-1, where 1 = perfectly uniform)
            if unique_digits > 1:
                expected_per_digit = total_generations / 10
                variance = sum((count - expected_per_digit) ** 2 for count in digit_counts.values()) / len(digit_counts)
                uniformity = 1.0 / (1.0 + variance / expected_per_digit) if expected_per_digit > 0 else 0
            else:
                uniformity = 0.1  # Low uniformity if only one digit used
            
            analysis[f"position_{position}"] = {
                "unique_digits": unique_digits,
                "total_count": total_generations,
                "uniformity": uniformity,
                "digit_distribution": dict(digit_counts)
            }
        
        return analysis
    
    def get_stats(self) -> dict:
        """Get generator statistics"""
        if not self.generation_history:
            return {"message": "No numbers generated yet"}
        
        history = np.array(self.generation_history)
        precision_analysis = self.analyze_precision_usage()
        
        return {
            "generated_count": len(self.generation_history),
            "mean": np.mean(history),
            "std": np.std(history),
            "min": np.min(history),
            "max": np.max(history),
            "precision_analysis": precision_analysis,
            "entropy_register_state": [q.value for q in self.entropy_register.qubits]
        }


def test_high_precision_generator():
    """Test the high-precision generator"""
    print("🌌 Testing High-Precision QCL Random Generator")
    print("=" * 60)
    
    generator = HighPrecisionQCLGenerator(seed=42)
    
    # Test 1: Generate high-precision decimals
    print("High-precision random numbers (15 decimal places):")
    for i in range(5):
        num = generator.generate_full_precision_decimal(15)
        print(f"  {i+1}: {num:.15f}")
    
    print()
    
    # Test 2: Generate as strings for ultra precision
    print("Ultra-precision as strings (25 decimal places):")
    for i in range(3):
        num_str = generator.generate_precision_string(25)
        print(f"  {i+1}: {num_str}")
    
    print()
    
    # Test 3: Multiple precision levels
    print("Different precision levels:")
    for precision in [5, 10, 15, 20]:
        num = generator.generate_full_precision_decimal(precision)
        print(f"  {precision:2d} digits: {num:.{min(precision, 15)}f}")
    
    print()
    
    # Test 4: Batch generation
    print("Batch generation (10 numbers, 12 digits):")
    batch = generator.generate_multiple_precision(10, 12)
    for i, num in enumerate(batch, 1):
        print(f"  {i:2d}: {num:.12f}")
    
    print()
    
    # Test 5: Analyze precision usage
    print("Analyzing precision usage (generating 100 samples)...")
    for _ in range(100):
        generator.generate_full_precision_decimal(10)
    
    stats = generator.get_stats()
    print("\nPrecision Analysis:")
    print(f"  Total generated: {stats['generated_count']}")
    print(f"  Mean: {stats['mean']:.10f}")
    print(f"  Std Dev: {stats['std']:.10f}")
    
    print("\nDigit Usage by Position:")
    for pos_key, pos_data in list(stats['precision_analysis'].items())[:5]:  # Show first 5 positions
        pos_num = pos_key.split('_')[1]
        print(f"  Position {pos_num}: {pos_data['unique_digits']}/10 digits used, "
              f"Uniformity: {pos_data['uniformity']:.3f}")


if __name__ == "__main__":
    test_high_precision_generator()