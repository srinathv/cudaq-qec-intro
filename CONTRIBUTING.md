# Contributing to CUDA-Q QEC Introduction

Thank you for your interest in contributing! This repository aims to provide clear, educational examples of quantum error correction workflows using CUDA-Q.

## How to Contribute

### Adding New Examples

1. **Choose the appropriate directory** based on the topic
2. **Write clear, well-commented code** that teaches concepts
3. **Include explanations** of what the code does and why
4. **Test your examples** to ensure they work
5. **Update relevant README files**

### Example Structure

Each example should include:

```python
"""
Brief Title

Explanation of the concept being demonstrated.

Key Concepts:
- Point 1
- Point 2
- Point 3
"""

# Clear, commented code with multiple examples
def example1_basic():
    """Example 1: Basic usage"""
    # Implementation
    pass

def example2_advanced():
    """Example 2: More advanced usage"""
    # Implementation
    pass

if __name__ == "__main__":
    example1_basic()
    example2_advanced()
    print("Key Takeaways:")
    print("1. ...")
```

### Code Style

**Python:**
- Follow PEP 8 style guidelines
- Use descriptive variable names
- Add docstrings to functions
- Include type hints where helpful

**C++:**
- Follow modern C++ style (C++17/20)
- Use RAII and smart pointers
- Clear variable names
- Comments explaining "why" not just "what"

### Topics Needed

We're looking for contributions in:

- [ ] More decoder examples (QLDPC, Tensor Network)
- [ ] Custom QEC code implementations
- [ ] GPU acceleration examples with CUDA kernels
- [ ] Advanced MPI patterns (fault tolerance, load balancing)
- [ ] Surface code examples
- [ ] Fault-tolerant gate implementations
- [ ] Performance benchmarking tools
- [ ] Real hardware integration examples
- [ ] Visualization tools for QEC circuits

### Pull Request Process

1. **Fork the repository**
2. **Create a feature branch** (`git checkout -b feature/new-example`)
3. **Commit your changes** with clear messages
4. **Test your code** thoroughly
5. **Update documentation** (READMEs, comments)
6. **Submit a pull request**

### Pull Request Guidelines

- One example per PR (unless closely related)
- Include a clear description of what the example demonstrates
- Ensure all examples run without errors
- Update the main README if adding new directories
- Follow existing naming conventions

### Example Commit Messages

```
Add tensor network decoder example

- Demonstrates GPU-accelerated tensor network decoding
- Compares performance with lookup table decoder
- Includes explanation of tensor network concepts
```

### Testing Your Contributions

Before submitting:

```bash
# Test Python examples
cd your_example_directory
python3 your_example.py

# Test C++ examples (if applicable)
nvq++ your_example.cpp -o test
./test

# Test MPI examples
mpirun -np 4 python3 your_mpi_example.py
```

### Documentation Standards

- **README files**: Include overview, usage, key concepts, and learning objectives
- **Code comments**: Explain complex QEC concepts, not obvious syntax
- **Inline documentation**: Docstrings for all public functions
- **Examples**: Multiple examples showing progression from basic to advanced

### Reporting Issues

Found a bug or have a suggestion?

1. **Check existing issues** to avoid duplicates
2. **Create a new issue** with:
   - Clear title
   - Description of the problem or suggestion
   - Steps to reproduce (for bugs)
   - Expected vs actual behavior
   - System information (OS, CUDA-Q version, etc.)

### Getting Help

- Read the [CUDA-Q QEC documentation](https://nvidia.github.io/cudaqx/components/qec/)
- Check existing examples for patterns
- Open an issue with questions
- Join the NVIDIA Developer Forums

## Code of Conduct

- Be respectful and constructive
- Focus on education and clarity
- Help others learn QEC concepts
- Provide helpful feedback on contributions

## Questions?

Open an issue or reach out to the maintainers. We're here to help make quantum error correction more accessible!

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
