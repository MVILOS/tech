#!/usr/bin/env python3
"""
Multi-Core Fibonacci Demonstration with Artificial Delay

This script demonstrates the benefits of multi-core processing
by adding artificial delays to make the benefits more visible.
"""

import time
import multiprocessing as mp
from concurrent.futures import ProcessPoolExecutor
import os


def fibonacci_with_delay(n, delay_factor=0.1):
    """Calculate Fibonacci with artificial delay to simulate real-world computation"""
    if n <= 1:
        return n
    
    # Add artificial delay to simulate computation time
    time.sleep(delay_factor * n / 10)
    
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def calculate_fibonacci_with_time(n, delay_factor=0.1):
    """Calculate Fibonacci number with delay and return timing information"""
    start_time = time.time()
    result = fibonacci_with_delay(n, delay_factor)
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
    
    # Use moderate numbers with artificial delay
    numbers = [20, 25, 30, 35, 40, 45]
    delay_factor = 0.05  # Adjust this to control computation time
    
    print(f"\nCalculating Fibonacci numbers: {numbers}")
    print(f"Using delay factor: {delay_factor} (simulates real computation time)")
    
    print(f"\n1. Using single core (sequential)...")
    
    # Sequential calculation
    start_time = time.time()
    sequential_results = []
    for n in numbers:
        result = calculate_fibonacci_with_time(n, delay_factor)
        sequential_results.append(result)
        print(f"F({n}) = {result['result']} (PID: {result['process_id']}, Time: {result['time']:.3f}s)")
    
    sequential_total_time = time.time() - start_time
    print(f"Sequential total time: {sequential_total_time:.3f}s")
    
    print(f"\n2. Using multiple cores (parallel)...")
    
    # Parallel calculation using ProcessPoolExecutor
    start_time = time.time()
    parallel_results = []
    
    with ProcessPoolExecutor(max_workers=os.cpu_count()) as executor:
        # Submit all tasks
        future_to_n = {executor.submit(calculate_fibonacci_with_time, n, delay_factor): n for n in numbers}
        
        # Collect results as they complete
        for future in future_to_n:
            result = future.result()
            parallel_results.append(result)
            print(f"F({result['n']}) = {result['result']} (PID: {result['process_id']}, Time: {result['time']:.3f}s)")
    
    parallel_total_time = time.time() - start_time
    print(f"Parallel total time: {parallel_total_time:.3f}s")
    
    # Performance comparison
    speedup = sequential_total_time / parallel_total_time
    efficiency = (speedup / os.cpu_count()) * 100
    
    print(f"\n=== Performance Analysis ===")
    print(f"Sequential time: {sequential_total_time:.3f}s")
    print(f"Parallel time: {parallel_total_time:.3f}s")
    print(f"Speedup: {speedup:.2f}x")
    print(f"Efficiency: {efficiency:.1f}%")
    
    if speedup > 1:
        print(f"✅ Parallel processing is {speedup:.2f}x faster!")
        print(f"✅ Time saved: {sequential_total_time - parallel_total_time:.3f}s")
    else:
        print(f"⚠️  Parallel processing is slower due to overhead")
    
    print(f"\n=== Key Insights ===")
    print("1. Each calculation runs in a separate process (different PIDs)")
    print("2. Parallel processing works best when:")
    print("   - Individual calculations take significant time")
    print("   - You have multiple independent calculations")
    print("   - The overhead of process creation is less than computation time")
    print("3. In real-world scenarios, this could be:")
    print("   - Complex mathematical computations")
    print("   - Data processing tasks")
    print("   - Machine learning model training")
    print("   - Image/video processing")


if __name__ == "__main__":
    # Set multiprocessing start method for Linux
    mp.set_start_method('fork', force=True)
    main()