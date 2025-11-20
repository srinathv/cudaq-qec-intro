"""
Repetition Code Example - Python

The repetition code is the simplest quantum error correction code.
It encodes 1 logical qubit into n physical qubits and protects against
bit-flip (X) errors.

Key Concepts:
- Code parameters: [[n, 1, n]] where n is the distance
- Uses n data qubits and (n-1) ancilla qubits
- Can correct up to floor((n-1)/2) bit-flip errors
"""

import cudaq
from cudaq_qec import *

def example1_create_repetition_code():
    """Example 1: Create a simple repetition code"""
    print("=== Example 1: Create Repetition Code ===")
    
    # Create a repetition code with distance 3
    # This means we use 3 physical qubits to encode 1 logical qubit
    code = repetition(3)
    
    print(f"Code parameters:")
    print(f"  Data qubits: {code.get_num_data_qubits()}")
    print(f"  Ancilla qubits: {code.get_num_ancilla_qubits()}")
    print(f"  Total qubits: {code.get_num_qubits()}")
    print(f"  Code distance: 3")
    print()

def example2_different_distances():
    """Example 2: Repetition codes with different distances"""
    print("=== Example 2: Different Code Distances ===")
    
    for distance in [3, 5, 7]:
        code = repetition(distance)
        max_errors = (distance - 1) // 2
        
        print(f"Distance {distance}:")
        print(f"  Data qubits: {code.get_num_data_qubits()}")
        print(f"  Ancilla qubits: {code.get_num_ancilla_qubits()}")
        print(f"  Can correct up to {max_errors} errors")
        print()

def example3_simple_decoder():
    """Example 3: Use a decoder with repetition code"""
    print("=== Example 3: Decoding with Repetition Code ===")
    
    code = repetition(3)
    
    # Create a lookup table decoder (simple, good for small codes)
    decoder = get_decoder("single_error_lut", code)
    
    print(f"Created decoder: single_error_lut")
    print(f"This decoder uses a lookup table to correct single errors")
    print()

def example4_memory_experiment():
    """Example 4: Run a memory experiment"""
    print("=== Example 4: Memory Experiment ===")
    
    code = repetition(5)
    decoder = get_decoder("single_error_lut", code)
    
    # Run a memory experiment:
    # - Encode a logical qubit
    # - Apply multiple rounds of error correction
    # - Decode and check if logical state is preserved
    
    print("Running memory experiment...")
    print(f"  Code distance: 5")
    print(f"  QEC rounds: 3")
    print(f"  Shots: 1000")
    
    result = sample_memory(
        code, 
        decoder, 
        rounds=3,      # Number of QEC cycles
        shots=1000     # Number of repetitions
    )
    
    print(f"\nResults:")
    print(f"  Logical error rate: {result.logical_error_rate:.4f}")
    print(f"  (Lower is better - indicates how well QEC preserved the state)")
    print()

def example5_with_noise():
    """Example 5: Memory experiment with noise model"""
    print("=== Example 5: Memory Experiment with Noise ===")
    
    code = repetition(5)
    decoder = get_decoder("single_error_lut", code)
    
    # Create a noise model (depolarizing noise)
    noise = cudaq.NoiseModel()
    
    # Add bit-flip errors with probability 0.001
    error_probability = 0.001
    noise.add_all_qubit_channel("x", cudaq.BitFlipChannel(error_probability))
    
    print(f"Noise model: Bit-flip errors with p = {error_probability}")
    print("Running memory experiment with noise...")
    
    result = sample_memory(
        code,
        decoder,
        rounds=5,
        shots=1000,
        noise_model=noise
    )
    
    print(f"\nResults with noise:")
    print(f"  Logical error rate: {result.logical_error_rate:.4f}")
    print()

if __name__ == "__main__":
    print("Repetition Code Examples\n")
    
    example1_create_repetition_code()
    example2_different_distances()
    example3_simple_decoder()
    example4_memory_experiment()
    example5_with_noise()
    
    print("=" * 60)
    print("Key Takeaways:")
    print("1. Repetition codes are simple but only protect against X errors")
    print("2. Higher distance = more physical qubits = better error correction")
    print("3. Memory experiments test how well QEC preserves quantum states")
    print("4. Logical error rate decreases with better QEC codes and decoders")
