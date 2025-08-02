#!/usr/bin/env python3
"""
Demonstration of Multi-Core Fibonacci Benefits

This script shows when multi-core processing provides benefits
by using larger numbers and multiple calculations.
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
    """Main function demonstrating multi-core Fibonacci benefits"""
    print("=== Multi-Core Fibonacci Demonstration ===")
    print(f"CPU cores available: {os.cpu_count()}")
    
    # Use larger numbers to show the benefits of parallel processing
    numbers = [35, 36, 37, 38, 39, 40, 41, 42]
    
    print(f"\nCalculating Fibonacci numbers: {numbers}")
    print("These are larger numbers that will take more time to compute.")
    
    print(f"\n1. Using single core (sequential)...")
    
    # Sequential calculation
    start_time = time.time()
    sequential_results = []
    for n in numbers:
        result = calculate_fibonacci_with_time(n)
        sequential_results.append(result)
        print(f"F({n}) = {result['result']} (PID: {result['process_id']}, Time: {result['time']:.4f}s)")
    
    sequential_total_time = time.time() - start_time
    print(f"Sequential total time: {sequential_total_time:.4f}s")
    
    print(f"\n2. Using multiple cores (parallel)...")
    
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
    efficiency = (speedup / os.cpu_count()) * 100
    
    print(f"\n=== Performance Analysis ===")
    print(f"Sequential time: {sequential_total_time:.4f}s")
    print(f"Parallel time: {parallel_total_time:.4f}s")
    print(f"Speedup: {speedup:.2f}x")
    print(f"Efficiency: {efficiency:.1f}%")
    
    if speedup > 1:
        print(f"✅ Parallel processing is {speedup:.2f}x faster!")
    else:
        print(f"⚠️  Parallel processing is slower due to overhead")
    
    print(f"\n=== Key Insights ===")
    print("1. Each calculation runs in a separate process (different PIDs)")
    print("2. Parallel processing works best when:")
    print("   - Calculations take significant time")
    print("   - You have multiple calculations to perform")
    print("   - The overhead of process creation is less than the computation time")
    print("3. For very small calculations, sequential processing may be faster")


if __name__ == "__main__":
    # Set multiprocessing start method for Linux
    mp.set_start_method('fork', force=True)
    main()