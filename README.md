# CUDA-Q Quantum Error Correction (QEC) Introduction

A comprehensive introduction to quantum error correction workflows using NVIDIA's CUDA-Q platform, featuring examples in Python, C++, CUDA, and MPI.

## Overview

This repository provides hands-on examples and tutorials for implementing quantum error correction using CUDA-Q QEC, a high-performance library that leverages GPU acceleration for syndrome decoding and error correction simulations.

### What is CUDA-Q QEC?

CUDA-Q QEC is part of the CUDA-QX library collection that provides:
- GPU-accelerated syndrome decoding for fast error correction
- Pre-built quantum error correcting codes (Steane, Repetition, Surface codes)
- Multiple decoder implementations (QLDPC, Tensor Network, Lookup Table)
- Real-time decoding capabilities for quantum hardware integration
- Python and C++ APIs for flexible development

## Repository Structure

- 01_getting_started/          Installation and basic setup
- 02_basic_qec_codes/          Steane and Repetition code examples (Python/C++)
- 03_decoders/                 Decoder implementations and comparisons (Python/C++)
- 04_memory_experiments/       Testing QEC code performance (Python/C++)
- 05_custom_codes/             Building custom QEC codes (Python/C++)
- 06_mpi_distributed/          Distributed QEC with MPI (Python/C++)
- 07_gpu_acceleration/         GPU optimization techniques
- 08_workflows/                End-to-end QEC workflows

## Quick Start

### Installation

```bash
pip install cudaq-qec
```

### Your First QEC Example

```python
import cudaq
from cudaq_qec import *

# Create a repetition code with distance 3
code = repetition(3)

# Create a decoder
decoder = decoder("single_error_lut", code)

# Run a memory experiment
result = sample_memory(code, decoder, rounds=5)
print(f"Logical error rate: {result.logical_error_rate}")
```

## Learning Path

### Beginner (Days 1-2)
1. 01_getting_started/ - Install CUDA-Q and understand QEC basics
2. 02_basic_qec_codes/ - Learn Steane and Repetition codes
3. 03_decoders/ - Understand syndrome decoding

### Intermediate (Days 3-4)
4. 04_memory_experiments/ - Test code performance with noise
5. 05_custom_codes/ - Build your own QEC codes
6. 07_gpu_acceleration/ - Optimize with GPU acceleration

### Advanced (Days 5+)
7. 06_mpi_distributed/ - Scale with MPI for large simulations
8. 08_workflows/ - Implement complete QEC workflows

## Pre-built QEC Codes

| Code | Parameters | Distance | Qubits | Description |
|------|------------|----------|--------|-------------|
| Steane | [[7,1,3]] | 3 | 7 data + 6 ancilla | CSS code with transversal gates |
| Repetition | [[n,1,n]] | n | n data + (n-1) ancilla | Bit-flip error protection |

## Available Decoders

| Decoder | GPU-Accelerated | Real-Time | Best For |
|---------|-----------------|-----------|----------|
| NVIDIA QLDPC | Yes | Yes | Production, large codes |
| Tensor Network | Yes | No | High accuracy, research |
| Lookup Table | No | Yes | Small codes, education |

## Resources

- [CUDA-Q QEC Documentation](https://nvidia.github.io/cudaqx/components/qec/introduction.html)
- [CUDA-Q Platform](https://nvidia.github.io/cuda-quantum/)
- [NVIDIA CUDA-Q GitHub](https://github.com/NVIDIA/cuda-quantum)

## License

MIT License
