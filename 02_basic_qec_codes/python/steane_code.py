"""
Steane Code Example - Python

The Steane code is a [[7,1,3]] CSS (Calderbank-Shor-Steane) code that
encodes 1 logical qubit into 7 physical qubits with distance 3.

Key Features:
- Protects against both X (bit-flip) and Z (phase-flip) errors
- Supports transversal gates (fault-tolerant operations)
- Uses 6 ancilla qubits (3 for X, 3 for Z stabilizers)
- Can correct any single-qubit error
"""

import cudaq
from cudaq_qec import *

def example1_create_steane_code():
    """Example 1: Create the Steane [[7,1,3]] code"""
    print("=== Example 1: Create Steane Code ===")
    
    # Create the Steane code
    code = steane()
    
    print(f"Steane Code [[7,1,3]]:")
    print(f"  Data qubits: {code.get_num_data_qubits()}")
    print(f"  Ancilla qubits: {code.get_num_ancilla_qubits()}")
    print(f"  Total qubits: {code.get_num_qubits()}")
    print(f"  Code distance: 3")
    print(f"  Logical qubits encoded: 1")
    print()
    print("Properties:")
    print("  - Protects against X and Z errors")
    print("  - Can correct any single-qubit error")
    print("  - Supports transversal CNOT and Hadamard")
    print()

def example2_steane_vs_repetition():
    """Example 2: Compare Steane to Repetition code"""
    print("=== Example 2: Steane vs Repetition ===")
    
    steane_code = steane()
    rep_code = repetition(7)
    
    print("Comparison (both use 7 data qubits):")
    print()
    print("Steane [[7,1,3]]:")
    print(f"  Total qubits: {steane_code.get_num_qubits()}")
    print("  Protects against: X and Z errors")
    print("  Can correct: Any single-qubit error")
    print()
    print("Repetition [[7,1,7]]:")
    print(f"  Total qubits: {rep_code.get_num_qubits()}")
    print("  Protects against: X errors only")
    print("  Can correct: Up to 3 bit-flip errors")
    print()

def example3_steane_decoder():
    """Example 3: Use different decoders with Steane code"""
    print("=== Example 3: Decoders for Steane Code ===")
    
    code = steane()
    
    # Lookup table decoder - good for small codes
    lut_decoder = get_decoder("single_error_lut", code)
    print("Lookup Table Decoder:")
    print("  - Fast for small codes")
    print("  - Exact decoding for single errors")
    print("  - Limited to small code distances")
    print()
    
    # For larger codes, you would use:
    # tensor_decoder = get_decoder("tensor_network_decoder", code)
    # qldpc_decoder = get_decoder("nv-qldpc-decoder", code)
    

def example4_steane_memory_experiment():
    """Example 4: Memory experiment with Steane code"""
    print("=== Example 4: Steane Memory Experiment ===")
    
    code = steane()
    decoder = get_decoder("single_error_lut", code)
    
    print("Running memory experiment...")
    print("  QEC rounds: 5")
    print("  Shots: 1000")
    
    result = sample_memory(
        code,
        decoder,
        rounds=5,
        shots=1000
    )
    
    print(f"\nResults:")
    print(f"  Logical error rate: {result.logical_error_rate:.4f}")
    print()

def example5_steane_with_depolarizing_noise():
    """Example 5: Steane code with depolarizing noise"""
    print("=== Example 5: Steane with Depolarizing Noise ===")
    
    code = steane()
    decoder = get_decoder("single_error_lut", code)
    
    # Depolarizing noise: X, Y, Z errors with equal probability
    noise = cudaq.NoiseModel()
    error_prob = 0.001
    
    # Add depolarizing channel (X, Y, Z errors)
    noise.add_all_qubit_channel("depolarization", 
                                cudaq.DepolarizationChannel(error_prob))
    
    print(f"Noise model: Depolarizing with p = {error_prob}")
    print("  (X, Y, Z errors occur with equal probability)")
    print()
    
    result = sample_memory(
        code,
        decoder,
        rounds=5,
        shots=1000,
        noise_model=noise
    )
    
    print(f"Results with depolarizing noise:")
    print(f"  Logical error rate: {result.logical_error_rate:.4f}")
    print()
    print("Note: Steane code can handle this noise because it")
    print("      protects against both X and Z errors (Y = XZ)")
    print()

if __name__ == "__main__":
    print("Steane Code Examples\n")
    
    example1_create_steane_code()
    example2_steane_vs_repetition()
    example3_steane_decoder()
    example4_steane_memory_experiment()
    example5_steane_with_depolarizing_noise()
    
    print("=" * 60)
    print("Key Takeaways:")
    print("1. Steane code is a CSS code protecting against X and Z errors")
    print("2. It's more powerful than repetition codes (same # qubits)")
    print("3. Supports fault-tolerant operations (transversal gates)")
    print("4. Good starting point for learning QEC beyond basic codes")
    print("5. Foundation for understanding larger CSS codes")
