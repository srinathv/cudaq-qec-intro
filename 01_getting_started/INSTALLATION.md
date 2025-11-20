# CUDA-Q QEC Installation Guide

This guide walks through installing CUDA-Q and the CUDA-Q QEC library.

## Prerequisites

### System Requirements
- Linux or macOS (Windows via WSL2)
- Python 3.8 or higher
- C++17 compatible compiler (GCC 9+, Clang 10+)
- CUDA Toolkit 11+ (optional, for GPU acceleration)
- MPI implementation (optional, for distributed examples)

### Check Your System

```bash
# Check Python version
python3 --version

# Check C++ compiler
g++ --version  # or clang++ --version

# Check CUDA (if available)
nvcc --version

# Check MPI (if available)
mpirun --version
```

## Installation Methods

### Method 1: Install via pip (Recommended)

```bash
# Install CUDA-Q QEC
pip install cudaq-qec

# Verify installation
python3 -c "import cudaq_qec; print('CUDA-Q QEC version:', cudaq_qec.__version__)"
```

### Method 2: Install CUDA-Q Platform + QEC

```bash
# Install full CUDA-Q platform
pip install cuda-quantum

# Install CUDA-Q QEC
pip install cudaq-qec

# Verify
python3 << 'PYEOF'
import cudaq
import cudaq_qec
print("CUDA-Q installed successfully")
print("CUDA-Q QEC installed successfully")
PYEOF
```

### Method 3: Build from Source (Advanced)

```bash
# Clone CUDA-Q repository
git clone https://github.com/NVIDIA/cuda-quantum.git
cd cuda-quantum

# Follow build instructions in the repository
# See: https://github.com/NVIDIA/cuda-quantum/blob/main/Building.md
```

## GPU Setup (Optional)

For GPU-accelerated decoding:

```bash
# Verify CUDA is available
nvidia-smi

# Install with CUDA support
pip install cudaq-qec[cuda]
```

## MPI Setup (Optional)

For distributed QEC examples:

```bash
# Ubuntu/Debian
sudo apt-get install libopenmpi-dev openmpi-bin

# macOS
brew install open-mpi

# Install mpi4py
pip install mpi4py

# Verify MPI
mpirun --version
```

## Testing Your Installation

### Test 1: Basic Import

```python
import cudaq
from cudaq_qec import *

print("✓ CUDA-Q QEC imported successfully")
```

### Test 2: Simple QEC Code

```python
from cudaq_qec import *

# Create a repetition code
code = repetition(3)
print(f"✓ Created repetition code with {code.get_num_data_qubits()} data qubits")

# Create a decoder
decoder = get_decoder("single_error_lut", code)
print("✓ Decoder created successfully")
```

### Test 3: Run Memory Experiment

```python
from cudaq_qec import *

code = repetition(3)
decoder = get_decoder("single_error_lut", code)

result = sample_memory(code, decoder, rounds=3, shots=100)
print(f"✓ Memory experiment completed")
print(f"  Logical error rate: {result.logical_error_rate:.4f}")
```

## Troubleshooting

### Issue: Import Error

```
ModuleNotFoundError: No module named 'cudaq_qec'
```

**Solution:**
```bash
# Ensure pip is up to date
pip install --upgrade pip

# Reinstall
pip install --force-reinstall cudaq-qec
```

### Issue: CUDA Not Found

```
RuntimeError: CUDA runtime not found
```

**Solution:**
- Install CUDA Toolkit: https://developer.nvidia.com/cuda-downloads
- Or use CPU-only mode (slower but works without GPU)

### Issue: MPI Errors

```
ImportError: No module named 'mpi4py'
```

**Solution:**
```bash
# Install MPI first
sudo apt-get install libopenmpi-dev  # Linux
brew install open-mpi                # macOS

# Then install mpi4py
pip install mpi4py
```

## Next Steps

Once installed, proceed to:
- `02_basic_qec_codes/` for your first QEC examples
- `03_decoders/` to learn about syndrome decoding
- Official docs: https://nvidia.github.io/cudaqx/components/qec/

## Additional Resources

- [CUDA-Q Documentation](https://nvidia.github.io/cuda-quantum/)
- [CUDA-QX Documentation](https://nvidia.github.io/cudaqx/)
- [CUDA Toolkit Download](https://developer.nvidia.com/cuda-downloads)
- [Open MPI](https://www.open-mpi.org/)
