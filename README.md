# Multi-Core Fibonacci Implementation in Python

This project demonstrates how to calculate Fibonacci numbers using multiple CPU cores in Python, showcasing different parallel processing approaches and their performance characteristics.

## Features

- **Multiple Fibonacci Algorithms**: Recursive, memoized, iterative, and matrix-based implementations
- **Parallel Processing Approaches**: Threading, multiprocessing, and concurrent.futures
- **Performance Benchmarking**: Compare different methods and parallel approaches
- **Cross-Platform Compatibility**: Works on Linux, macOS, and Windows

## Files

- `fibonacci_multicore.py` - Comprehensive implementation with multiple approaches
- `simple_fibonacci_multicore.py` - Simple, focused example for learning
- `requirements.txt` - Dependencies (none required - uses standard library)

## Quick Start

### Simple Example
```bash
python simple_fibonacci_multicore.py
```

### Comprehensive Example
```bash
python fibonacci_multicore.py
```

## Usage Examples

### Basic Usage
```python
from fibonacci_multicore import FibonacciCalculator

# Initialize calculator
calculator = FibonacciCalculator()

# Calculate single Fibonacci number
result = calculator.calculate_single(35, method='iterative')
print(f"F(35) = {result['result']}")

# Calculate range using multiple cores
results, total_time = calculator.calculate_range_multiprocessing(30, 35)
print(f"Total time: {total_time:.4f}s")
```

### Available Methods

1. **Recursive**: Simple but inefficient for large numbers
2. **Memoized**: Uses caching for better performance
3. **Iterative**: Most efficient for most use cases
4. **Matrix**: Very efficient for large numbers

### Parallel Approaches

1. **Threading**: Good for I/O-bound tasks (limited by Python's GIL for CPU-bound)
2. **Multiprocessing**: Bypasses GIL, excellent for CPU-intensive calculations
3. **ProcessPoolExecutor**: Recommended high-level interface for multiprocessing

## Performance Characteristics

- **Sequential vs Parallel**: Parallel processing can provide significant speedup for multiple calculations
- **Method Efficiency**: Matrix method is fastest for large numbers, iterative for medium numbers
- **Core Utilization**: Automatically uses all available CPU cores

## System Requirements

- Python 3.7 or higher
- No external dependencies required
- Linux/macOS/Windows compatible

## Key Concepts

### Why Multiprocessing for Fibonacci?

Fibonacci calculations are CPU-intensive tasks that benefit from parallel processing. Python's Global Interpreter Lock (GIL) limits threading performance for CPU-bound tasks, making multiprocessing the preferred approach.

### Process vs Thread

- **Processes**: Separate memory spaces, bypass GIL, better for CPU-intensive tasks
- **Threads**: Shared memory, limited by GIL, better for I/O-bound tasks

### Concurrent.futures

The `concurrent.futures` module provides a high-level interface for both threading and multiprocessing, making it easier to write parallel code.

## Benchmarking

The comprehensive example includes benchmarking capabilities:

```python
# Benchmark different calculation methods
benchmark_results = calculator.benchmark_methods(n=35)

# Compare parallel approaches
parallel_results = calculator.compare_parallel_approaches(30, 35)
```

## Troubleshooting

### Common Issues

1. **Multiprocessing on macOS**: Uses 'spawn' method by default
2. **Memory usage**: Large numbers may require significant memory
3. **Process overhead**: Small calculations may not benefit from parallelization

### Platform-Specific Notes

- **Linux**: Uses 'fork' method for multiprocessing
- **macOS**: Uses 'spawn' method for multiprocessing
- **Windows**: Uses 'spawn' method for multiprocessing

## License

This project is open source and available under the MIT License.