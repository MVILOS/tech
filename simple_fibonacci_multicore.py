#!/usr/bin/env python3
"""
Simple Multi-Core Fibonacci Example

This demonstrates the basic concepts of parallel Fibonacci calculation
using Python's multiprocessing module.
"""

import time
import multiprocessing as mp
from concurrent.futures import ProcessPoolExecutor
import os


def fibonacci(n):
    """Calculate the nth Fibonacci number iteratively"""
    if n <= 1:
        return n
    
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def calculate_fibonacci_with_time(n):
    """Calculate Fibonacci number and return with timing information"""
    start_time = time.time()
    result = fibonacci(n)
    end_time = time.time()
    
    return {
        'n': n,
        'result': result,
        'time': end_time - start_time,
        'process_id': os.getpid()
    }


def main():
    """Main function demonstrating multi-core Fibonacci calculation"""
    print("=== Simple Multi-Core Fibonacci Calculator ===")
    print(f"CPU cores available: {os.cpu_count()}")
    
    # Numbers to calculate
    numbers = [30, 31, 32, 33, 34, 35]
    
    print(f"\nCalculating Fibonacci numbers: {numbers}")
    print("Using single core (sequential)...")
    
    # Sequential calculation
    start_time = time.time()
    sequential_results = []
    for n in numbers:
        result = calculate_fibonacci_with_time(n)
        sequential_results.append(result)
        print(f"F({n}) = {result['result']} (PID: {result['process_id']}, Time: {result['time']:.4f}s)")
    
    sequential_total_time = time.time() - start_time
    print(f"Sequential total time: {sequential_total_time:.4f}s")
    
    print(f"\nUsing multiple cores (parallel)...")
    
    # Parallel calculation using ProcessPoolExecutor
    start_time = time.time()
    parallel_results = []
    
    with ProcessPoolExecutor(max_workers=os.cpu_count()) as executor:
        # Submit all tasks
        future_to_n = {executor.submit(calculate_fibonacci_with_time, n): n for n in numbers}
        
        # Collect results as they complete
        for future in future_to_n:
            result = future.result()
            parallel_results.append(result)
            print(f"F({result['n']}) = {result['result']} (PID: {result['process_id']}, Time: {result['time']:.4f}s)")
    
    parallel_total_time = time.time() - start_time
    print(f"Parallel total time: {parallel_total_time:.4f}s")
    
    # Performance comparison
    speedup = sequential_total_time / parallel_total_time
    print(f"\n=== Performance Summary ===")
    print(f"Sequential time: {sequential_total_time:.4f}s")
    print(f"Parallel time: {parallel_total_time:.4f}s")
    print(f"Speedup: {speedup:.2f}x")
    print(f"Efficiency: {(speedup / os.cpu_count()) * 100:.1f}%")


if __name__ == "__main__":
    # Set multiprocessing start method for Linux
    mp.set_start_method('fork', force=True)
    main()