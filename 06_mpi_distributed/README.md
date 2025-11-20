# Distributed QEC with MPI

Learn how to scale quantum error correction simulations using MPI (Message Passing Interface) for distributed computing.

## Overview

MPI enables running QEC experiments across multiple processes/nodes, allowing:
- **Parallel shot execution** - Distribute shots across ranks
- **Parameter sweeps** - Test different configurations in parallel  
- **Large-scale simulations** - Handle computations too large for one node
- **Near-linear speedup** - Achieve ~N× speedup with N MPI ranks

## Contents

### Python Examples
- `python/distributed_memory_experiment.py` - Distribute shots across MPI ranks
- `python/parameter_sweep_mpi.py` - Parallel parameter exploration
- `python/multi_code_comparison.py` - Compare different codes simultaneously

### C++ Examples (Coming Soon)
- `cpp/mpi_qec_simulation.cpp` - High-performance distributed QEC
- `cpp/scalability_benchmark.cpp` - MPI scaling analysis

## Prerequisites

### Install MPI

**Ubuntu/Debian:**
```bash
sudo apt-get install libopenmpi-dev openmpi-bin
```

**macOS:**
```bash
brew install open-mpi
```

**Verify:**
```bash
mpirun --version
```

### Install mpi4py (for Python)

```bash
pip install mpi4py
```

## Quick Start

### Run Distributed Example

```bash
cd 06_mpi_distributed/python

# Run with 4 MPI ranks
mpirun -np 4 python3 distributed_memory_experiment.py
```

### Expected Output

```
=== Distributed QEC Memory Experiment ===
MPI ranks: 4
Total shots: 10000
Shots per rank: ~2500
...
[Rank 0] Running 2500 shots...
[Rank 1] Running 2500 shots...
[Rank 2] Running 2500 shots...
[Rank 3] Running 2500 shots...

=== Results ===
Total shots: 10000
Global error rate: 0.001234
Speedup: ~4x (with 4 MPI ranks)
```

## Key Concepts

### MPI Basics for QEC

**Rank**: Each MPI process has a unique ID (0, 1, 2, ...)
**Size**: Total number of MPI processes
**Communication**: Ranks exchange data via MPI operations

### Common MPI Patterns

**1. Distribute Shots**
```python
comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

# Each rank runs a portion of total shots
my_shots = total_shots // size
result = sample_memory(code, decoder, shots=my_shots)

# Gather results at rank 0
all_results = comm.gather(result, root=0)
```

**2. Reduce Results**
```python
# Each rank computes partial result
local_errors = result.logical_error_rate * my_shots

# Sum across all ranks
total_errors = comm.reduce(local_errors, op=MPI.SUM, root=0)
```

**3. Parameter Sweep**
```python
# Each rank tests different parameter
distances = [3, 5, 7, 9]
my_distance = distances[rank]

code = repetition(my_distance)
# Run experiment...

# Gather all results
all_results = comm.gather((my_distance, error_rate), root=0)
```

## Examples Explained

### Example 1: Distributed Memory Experiment

Distributes shot execution across MPI ranks:
- **Use case**: Large shot counts (millions)
- **Speedup**: Near-linear with # of ranks
- **Limitation**: Communication overhead for small jobs

### Example 2: Parameter Sweep

Different ranks test different parameters:
- **Use case**: Exploring code distances, noise levels, etc.
- **Speedup**: Perfect parallelization (no communication)
- **Benefit**: Fast exploration of parameter space

### Example 3: Multi-Code Comparison

Compare different QEC codes in parallel:
- **Use case**: Benchmarking multiple codes
- **Pattern**: Each rank runs different code
- **Output**: Side-by-side comparison

## Performance Considerations

### When to Use MPI

**Good for:**
- Large shot counts (>10,000 shots)
- Parameter sweeps (multiple configurations)
- Multi-code comparisons
- HPC cluster environments

**Not needed for:**
- Small experiments (<1,000 shots)
- Single configuration testing
- Quick prototyping

### Scalability

Expected speedup with N ranks:
- **Embarrassingly parallel**: ~N× speedup
- **With communication**: (0.8-0.95)N× speedup
- **Strong scaling**: Fixed problem size, more ranks
- **Weak scaling**: Problem size grows with ranks

## Running on HPC Clusters

### SLURM Example

```bash
#!/bin/bash
#SBATCH --nodes=4
#SBATCH --ntasks-per-node=8
#SBATCH --time=01:00:00

module load openmpi cuda-q

mpirun -np 32 python3 distributed_memory_experiment.py
```

### PBS Example

```bash
#!/bin/bash
#PBS -l nodes=4:ppn=8
#PBS -l walltime=01:00:00

cd $PBS_O_WORKDIR
mpirun -np 32 python3 distributed_memory_experiment.py
```

## Common MPI Commands

```bash
# Run with 4 processes locally
mpirun -np 4 python3 script.py

# Run across nodes (cluster)
mpirun -np 16 --hostfile hosts.txt python3 script.py

# Bind to cores for performance
mpirun -np 4 --bind-to core python3 script.py

# Display rank mapping
mpirun -np 4 --display-map python3 script.py
```

## Debugging MPI Programs

### Check rank information
```python
print(f"Rank {rank}/{size} on host {MPI.Get_processor_name()}")
```

### Synchronization barriers
```python
comm.Barrier()  # Wait for all ranks
```

### Debugging single rank
```bash
mpirun -np 4 xterm -e gdb --args python3 script.py
```

## Next Steps

After mastering MPI:
- `07_gpu_acceleration/` - Combine MPI + GPU for maximum performance
- `08_workflows/` - Build production QEC pipelines

## Resources

- [MPI Tutorial](https://mpitutorial.com/)
- [mpi4py Documentation](https://mpi4py.readthedocs.io/)
- [CUDA-Q MPI Examples](https://nvidia.github.io/cuda-quantum/)

## Performance Tips

1. **Minimize communication** - Compute locally, gather results once
2. **Load balance** - Distribute work evenly across ranks
3. **Use collectives** - MPI_Reduce faster than manual gathering
4. **Profile** - Identify communication bottlenecks
5. **GPU + MPI** - Each rank can use a GPU for hybrid parallelism
