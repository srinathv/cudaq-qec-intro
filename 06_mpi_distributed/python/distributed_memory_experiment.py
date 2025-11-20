"""
Distributed QEC Memory Experiment with MPI

This example demonstrates how to run quantum error correction experiments
across multiple MPI ranks, distributing the computational workload.

Use case: Large-scale QEC simulations with many shots or rounds

Run with:
    mpirun -np 4 python3 distributed_memory_experiment.py
"""

from mpi4py import MPI
import cudaq
from cudaq_qec import *
import numpy as np

def distributed_memory_experiment():
    """Run distributed memory experiment across MPI ranks"""
    
    # Get MPI information
    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()
    size = comm.Get_size()
    
    # Configuration
    code_distance = 5
    total_shots = 10000
    rounds = 5
    
    # Divide shots among MPI ranks
    shots_per_rank = total_shots // size
    extra_shots = total_shots % size
    
    # Distribute extra shots to first few ranks
    my_shots = shots_per_rank + (1 if rank < extra_shots else 0)
    
    if rank == 0:
        print(f"=== Distributed QEC Memory Experiment ===")
        print(f"MPI ranks: {size}")
        print(f"Total shots: {total_shots}")
        print(f"Shots per rank: ~{shots_per_rank}")
        print(f"Code distance: {code_distance}")
        print(f"QEC rounds: {rounds}")
        print()
    
    # Each rank creates its own code and decoder
    code = repetition(code_distance)
    decoder = get_decoder("single_error_lut", code)
    
    # Add noise model
    noise = cudaq.NoiseModel()
    error_prob = 0.001
    noise.add_all_qubit_channel("x", cudaq.BitFlipChannel(error_prob))
    
    # Run memory experiment on this rank
    print(f"[Rank {rank}] Running {my_shots} shots...")
    
    result = sample_memory(
        code,
        decoder,
        rounds=rounds,
        shots=my_shots,
        noise_model=noise
    )
    
    # Gather results from all ranks
    local_errors = result.logical_error_rate * my_shots
    total_errors = comm.reduce(local_errors, op=MPI.SUM, root=0)
    total_shots_check = comm.reduce(my_shots, op=MPI.SUM, root=0)
    
    # Rank 0 computes and displays final results
    if rank == 0:
        global_error_rate = total_errors / total_shots_check
        print()
        print(f"=== Results ===")
        print(f"Total shots: {total_shots_check}")
        print(f"Logical errors: {int(total_errors)}")
        print(f"Global error rate: {global_error_rate:.6f}")
        print()
        print(f"Speedup: ~{size}x (with {size} MPI ranks)")

def distributed_parameter_sweep():
    """Distribute different code parameters across ranks"""
    
    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()
    size = comm.Get_size()
    
    # Each rank tests a different code distance
    distances = [3, 5, 7, 9, 11, 13, 15]
    
    if rank < len(distances):
        distance = distances[rank]
        
        print(f"[Rank {rank}] Testing distance {distance}...")
        
        code = repetition(distance)
        decoder = get_decoder("single_error_lut", code)
        
        # Add noise
        noise = cudaq.NoiseModel()
        noise.add_all_qubit_channel("x", cudaq.BitFlipChannel(0.001))
        
        # Run experiment
        result = sample_memory(
            code,
            decoder,
            rounds=5,
            shots=1000,
            noise_model=noise
        )
        
        # Gather results
        all_results = comm.gather((distance, result.logical_error_rate), root=0)
        
        if rank == 0:
            print()
            print("=== Parameter Sweep Results ===")
            print(f"{'Distance':<10} {'Error Rate':<15} {'Improvement':<15}")
            print("-" * 40)
            
            baseline = None
            for dist, err_rate in sorted(all_results):
                if baseline is None:
                    baseline = err_rate
                    improvement = "baseline"
                else:
                    improvement = f"{baseline/err_rate:.2f}x"
                
                print(f"{dist:<10} {err_rate:<15.6f} {improvement:<15}")

if __name__ == "__main__":
    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()
    
    if rank == 0:
        print("\n" + "="*60)
        print("MPI Distributed QEC Examples")
        print("="*60 + "\n")
    
    # Example 1: Distribute shots across ranks
    distributed_memory_experiment()
    
    comm.Barrier()
    
    if rank == 0:
        print("\n" + "="*60 + "\n")
    
    # Example 2: Distribute parameter sweep
    distributed_parameter_sweep()
    
    if rank == 0:
        print("\n" + "="*60)
        print("Key Takeaways:")
        print("1. MPI enables scaling QEC simulations to large shot counts")
        print("2. Different ranks can test different parameters in parallel")
        print("3. Results are gathered and reduced using MPI collectives")
        print("4. Near-linear speedup for embarrassingly parallel workloads")
        print("="*60)
