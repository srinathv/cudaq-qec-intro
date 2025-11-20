# Basic QEC Codes

Introduction to fundamental quantum error correction codes using CUDA-Q QEC.

## Overview

This directory contains examples of the two basic QEC codes provided by CUDA-Q:

1. **Repetition Code** - Simple code protecting against bit-flip (X) errors
2. **Steane Code** - More advanced CSS code protecting against X and Z errors

## Contents

### Python Examples
- `python/repetition_code.py` - Repetition code with different distances
- `python/steane_code.py` - Steane [[7,1,3]] code examples

### C++ Examples
- `cpp/repetition_code.cpp` - C++ implementation of repetition code
- `cpp/steane_code.cpp` - C++ implementation of Steane code

## Quick Start

### Python

```bash
cd 02_basic_qec_codes/python

# Run repetition code examples
python3 repetition_code.py

# Run Steane code examples
python3 steane_code.py
```

### C++ (Coming Soon)

```bash
cd 02_basic_qec_codes/cpp

# Compile
nvq++ repetition_code.cpp -o repetition_code

# Run
./repetition_code
```

## Code Comparison

| Code | Parameters | Qubits | Distance | Protects Against | Difficulty |
|------|------------|--------|----------|------------------|------------|
| Repetition | [[n,1,n]] | n data + (n-1) ancilla | n | X errors only | Beginner |
| Steane | [[7,1,3]] | 7 data + 6 ancilla | 3 | X and Z errors | Intermediate |

## Key Concepts

### Repetition Code
- **Purpose**: Educational introduction to QEC
- **Protection**: Bit-flip (X) errors only
- **Usage**: Understanding basic syndrome extraction and decoding
- **Example**: Distance 5 code can correct up to 2 bit-flip errors

### Steane Code
- **Purpose**: First practical QEC code
- **Protection**: Both X (bit-flip) and Z (phase-flip) errors
- **Usage**: Foundation for CSS codes and fault-tolerant computing
- **Example**: Can correct any single-qubit error (X, Y, or Z)

## Learning Objectives

After completing these examples, you should understand:

1. How QEC codes encode logical qubits into physical qubits
2. The relationship between code distance and error correction capability
3. Syndrome extraction and measurement
4. Basic decoding with lookup tables
5. Memory experiments to test QEC performance
6. Adding noise models to simulations

## Next Steps

After mastering basic codes, proceed to:
- `03_decoders/` - Learn about different decoding algorithms
- `04_memory_experiments/` - Advanced testing and performance analysis
- `05_custom_codes/` - Build your own QEC codes

## Common Interview Questions

1. **Q**: What's the difference between code distance and number of qubits?
   **A**: Distance determines how many errors can be corrected. More qubits 
   generally means higher distance, but encoding efficiency varies.

2. **Q**: Why can't repetition codes correct phase-flip errors?
   **A**: Repetition codes only replicate in the computational basis (|0⟩, |1⟩).
   Phase flips occur in the superposition basis and require Z-basis stabilizers.

3. **Q**: What makes Steane code "CSS"?
   **A**: CSS (Calderbank-Shor-Steane) codes have separate X and Z stabilizers,
   making them efficient and supporting transversal gates.

4. **Q**: How does code distance relate to error correction?
   **A**: Distance d means you can detect up to d-1 errors and correct up to
   floor((d-1)/2) errors.

## Resources

- [QEC Theory Primer](https://en.wikipedia.org/wiki/Quantum_error_correction)
- [CSS Codes](https://en.wikipedia.org/wiki/CSS_code)
- [CUDA-Q QEC Docs](https://nvidia.github.io/cudaqx/components/qec/)
