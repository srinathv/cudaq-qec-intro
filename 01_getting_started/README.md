# Getting Started with CUDA-Q QEC

Welcome! This directory contains everything you need to get started with quantum error correction using CUDA-Q.

## What You'll Learn

- How to install CUDA-Q and CUDA-Q QEC
- Basic QEC terminology and concepts
- Running your first QEC example
- Setting up GPU acceleration (optional)
- Configuring MPI for distributed simulations (optional)

## Files

- `INSTALLATION.md` - Detailed installation guide for all platforms
- `quick_start.py` - Your first QEC example (Python)
- `qec_basics.md` - Introduction to QEC concepts

## Quick Start

### 1. Install CUDA-Q QEC

```bash
pip install cudaq-qec
```

### 2. Verify Installation

```python
import cudaq
from cudaq_qec import *
print("CUDA-Q QEC is ready!")
```

### 3. Run Your First Example

```python
# Create a simple repetition code
code = repetition(3)

# Create a decoder
decoder = get_decoder("single_error_lut", code)

# Run a memory experiment
result = sample_memory(code, decoder, rounds=3, shots=100)
print(f"Logical error rate: {result.logical_error_rate:.4f}")
```

## QEC Basics

### What is Quantum Error Correction?

Quantum computers are noisy - qubits decohere and operations have errors. QEC protects quantum information by encoding it redundantly.

**Key Concepts:**
- **Logical Qubit**: The protected quantum information
- **Physical Qubits**: The actual qubits used for encoding
- **Code Distance**: How many errors can be corrected
- **Syndrome**: Measurement results indicating errors
- **Decoder**: Algorithm to infer errors from syndromes

### The QEC Workflow

```
Encode → Detect Errors → Decode → Correct
   ↑                                  ↓
   └──────────── Repeat ──────────────┘
```

1. **Encode** a logical qubit into multiple physical qubits
2. **Measure syndromes** without destroying quantum information
3. **Decode** syndromes to infer likely errors
4. **Apply corrections** based on decoder output
5. **Repeat** for multiple QEC rounds

## Prerequisites

**Required:**
- Python 3.8+
- Basic understanding of quantum computing

**Optional:**
- NVIDIA GPU (for GPU acceleration)
- MPI (for distributed examples)
- C++ compiler (for C++ examples)

## Next Steps

After completing this section:

1. Go to `02_basic_qec_codes/` to learn about specific QEC codes
2. Explore `03_decoders/` to understand decoding algorithms
3. Try `04_memory_experiments/` to test QEC performance

## Resources

- [CUDA-Q QEC Documentation](https://nvidia.github.io/cudaqx/components/qec/)
- [QEC Introduction (Wikipedia)](https://en.wikipedia.org/wiki/Quantum_error_correction)
- [CUDA-Q Samples](https://github.com/NVIDIA/cuda-quantum)

## Troubleshooting

**Issue: Cannot import cudaq_qec**
```bash
pip install --upgrade cudaq-qec
```

**Issue: GPU not detected**
- Verify CUDA installation: `nvidia-smi`
- Install CUDA Toolkit if needed

See `INSTALLATION.md` for detailed troubleshooting.
