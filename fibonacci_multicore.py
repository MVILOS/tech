#!/usr/bin/env python3
"""
Multi-core Fibonacci Implementation in Python

This module provides several approaches to calculate Fibonacci numbers using multiple cores:
1. Threading (good for I/O-bound tasks, limited by GIL for CPU-bound)
2. Multiprocessing (bypasses GIL, good for CPU-bound tasks)
3. Concurrent.futures (high-level interface for both threading and multiprocessing)
4. ProcessPoolExecutor (recommended for CPU-intensive calculations)

Author: AI Assistant
"""

import time
import threading
import multiprocessing as mp
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor, as_completed
from functools import lru_cache
import os
import sys


def fibonacci_recursive(n):
    """Recursive Fibonacci implementation (inefficient for large numbers)"""
    if n <= 1:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


@lru_cache(maxsize=None)
def fibonacci_memoized(n):
    """Memoized Fibonacci implementation (much more efficient)"""
    if n <= 1:
        return n
    return fibonacci_memoized(n - 1) + fibonacci_memoized(n - 2)


def fibonacci_iterative(n):
    """Iterative Fibonacci implementation (most efficient for large numbers)"""
    if n <= 1:
        return n
    
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def fibonacci_matrix(n):
    """Matrix-based Fibonacci implementation (very efficient for large numbers)"""
    def matrix_multiply(a, b):
        return [
            [a[0][0] * b[0][0] + a[0][1] * b[1][0], a[0][0] * b[0][1] + a[0][1] * b[1][1]],
            [a[1][0] * b[0][0] + a[1][1] * b[1][0], a[1][0] * b[0][1] + a[1][1] * b[1][1]]
        ]
    
    def matrix_power(matrix, power):
        if power == 0:
            return [[1, 0], [0, 1]]
        if power == 1:
            return matrix
        
        half = matrix_power(matrix, power // 2)
        squared = matrix_multiply(half, half)
        
        if power % 2 == 0:
            return squared
        else:
            return matrix_multiply(squared, matrix)
    
    if n <= 1:
        return n
    
    matrix = [[1, 1], [1, 0]]
    result = matrix_power(matrix, n - 1)
    return result[0][0]


def calculate_single_fibonacci(n, method='iterative'):
    """Calculate a single Fibonacci number (standalone function for multiprocessing)"""
    methods = {
        'recursive': fibonacci_recursive,
        'memoized': fibonacci_memoized,
        'iterative': fibonacci_iterative,
        'matrix': fibonacci_matrix
    }
    
    if method not in methods:
        raise ValueError(f"Unknown method: {method}")
    
    start_time = time.time()
    result = methods[method](n)
    end_time = time.time()
    
    return {
        'n': n,
        'result': result,
        'method': method,
        'time': end_time - start_time
    }


class FibonacciCalculator:
    """Main class for multi-core Fibonacci calculations"""
    
    def __init__(self, max_workers=None):
        self.max_workers = max_workers or min(32, (os.cpu_count() or 1) + 4)
        self.results = {}
    
    def calculate_single(self, n, method='iterative'):
        """Calculate a single Fibonacci number"""
        return calculate_single_fibonacci(n, method)
    
    def calculate_range_threading(self, start_n, end_n, method='iterative'):
        """Calculate Fibonacci numbers using threading"""
        print(f"Calculating Fibonacci numbers {start_n} to {end_n} using threading...")
        
        def worker(n):
            return self.calculate_single(n, method)
        
        start_time = time.time()
        results = []
        
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            futures = {executor.submit(worker, n): n for n in range(start_n, end_n + 1)}
            
            for future in as_completed(futures):
                result = future.result()
                results.append(result)
                print(f"Thread completed: F({result['n']}) = {result['result']} in {result['time']:.6f}s")
        
        total_time = time.time() - start_time
        return results, total_time
    
    def calculate_range_multiprocessing(self, start_n, end_n, method='iterative'):
        """Calculate Fibonacci numbers using multiprocessing"""
        print(f"Calculating Fibonacci numbers {start_n} to {end_n} using multiprocessing...")
        
        start_time = time.time()
        results = []
        
        with ProcessPoolExecutor(max_workers=self.max_workers) as executor:
            futures = {executor.submit(calculate_single_fibonacci, n, method): n for n in range(start_n, end_n + 1)}
            
            for future in as_completed(futures):
                result = future.result()
                results.append(result)
                print(f"Process completed: F({result['n']}) = {result['result']} in {result['time']:.6f}s")
        
        total_time = time.time() - start_time
        return results, total_time
    
    def calculate_range_manual_multiprocessing(self, start_n, end_n, method='iterative'):
        """Calculate Fibonacci numbers using manual multiprocessing"""
        print(f"Calculating Fibonacci numbers {start_n} to {end_n} using manual multiprocessing...")
        
        def worker(n, method, result_queue):
            result = calculate_single_fibonacci(n, method)
            result_queue.put(result)
        
        start_time = time.time()
        results = []
        processes = []
        result_queue = mp.Queue()
        
        # Create processes
        for n in range(start_n, end_n + 1):
            p = mp.Process(target=worker, args=(n, method, result_queue))
            processes.append(p)
            p.start()
        
        # Collect results
        for _ in range(len(processes)):
            result = result_queue.get()
            results.append(result)
            print(f"Process completed: F({result['n']}) = {result['result']} in {result['time']:.6f}s")
        
        # Wait for all processes to complete
        for p in processes:
            p.join()
        
        total_time = time.time() - start_time
        return results, total_time
    
    def benchmark_methods(self, n=35):
        """Benchmark different Fibonacci calculation methods"""
        print(f"\n=== Benchmarking Fibonacci methods for n={n} ===")
        
        methods = ['recursive', 'memoized', 'iterative', 'matrix']
        results = {}
        
        for method in methods:
            print(f"\nTesting {method} method...")
            result = self.calculate_single(n, method)
            results[method] = result
            print(f"F({n}) = {result['result']} in {result['time']:.6f}s")
        
        return results
    
    def compare_parallel_approaches(self, start_n=30, end_n=35):
        """Compare different parallel approaches"""
        print(f"\n=== Comparing parallel approaches for range {start_n}-{end_n} ===")
        
        approaches = [
            ('Threading', self.calculate_range_threading),
            ('Multiprocessing', self.calculate_range_multiprocessing),
            ('Manual Multiprocessing', self.calculate_range_manual_multiprocessing)
        ]
        
        results = {}
        
        for name, approach in approaches:
            print(f"\n--- {name} ---")
            try:
                results_list, total_time = approach(start_n, end_n, 'iterative')
                results[name] = {
                    'total_time': total_time,
                    'results': results_list
                }
                print(f"{name} total time: {total_time:.6f}s")
            except Exception as e:
                print(f"Error with {name}: {e}")
                results[name] = {'error': str(e)}
        
        return results


def main():
    """Main function to demonstrate multi-core Fibonacci calculations"""
    print("=== Multi-Core Fibonacci Calculator ===")
    print(f"CPU cores available: {os.cpu_count()}")
    print(f"Python version: {sys.version}")
    
    # Initialize calculator
    calculator = FibonacciCalculator()
    
    # Benchmark different methods
    benchmark_results = calculator.benchmark_methods(n=35)
    
    # Compare parallel approaches
    parallel_results = calculator.compare_parallel_approaches(30, 35)
    
    # Demonstrate large number calculation
    print(f"\n=== Large Number Calculation ===")
    large_n = 1000
    print(f"Calculating F({large_n}) using matrix method...")
    start_time = time.time()
    result = calculator.calculate_single(large_n, 'matrix')
    end_time = time.time()
    print(f"F({large_n}) = {result['result']}")
    print(f"Calculation time: {end_time - start_time:.6f}s")
    
    # Summary
    print(f"\n=== Summary ===")
    print("Multi-core Fibonacci calculator ready!")
    print("Available methods: recursive, memoized, iterative, matrix")
    print("Available parallel approaches: threading, multiprocessing, manual multiprocessing")


if __name__ == "__main__":
    # Set multiprocessing start method for compatibility
    if sys.platform.startswith('linux'):
        mp.set_start_method('fork', force=True)
    elif sys.platform.startswith('darwin'):
        mp.set_start_method('spawn', force=True)
    
    main()