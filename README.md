# Classical Mechanics Problem Solver

A comprehensive project for solving classical mechanics problems using analytical methods and symbolic computation with Python.

## Project Structure

```
classic-mechanics/
├── knowledge/                     # Theoretical foundations and reference materials
│   ├── README.md                  # Knowledge base overview
│   ├── appendix.md                # Appendix
│   └── domain/                    # Domain theory
│       └── domain-knowledge.md    # Core definitions and equations
├── problems/                      # Problem statements and solutions
│   ├── README.md                  # Problems overview
│   └── domain/                    # Lagrangian mechanics problems
│       ├── problem.md             # Domain problem statement
│       ├── solution.md            # Detailed analytical solution
│       ├── script.py              # SymPy verification script
├── .cursorignore                  # AI indexing configuration
└── requirements.txt               # Python dependencies
```

## Features

- **Separated Knowledge Base**: Theoretical foundations isolated in `knowledge/` for clean AI indexing
- **Detailed Problem Solutions**: Step-by-step derivations with proper LaTeX formatting
- **Symbolic Verification**: Python scripts using SymPy to verify analytical results
- **Physical Interpretations**: Clear explanations of the physical meaning behind equations
- **Modular Organization**: Problems and theory organized separately by mechanics topics

## Getting Started

### Prerequisites

- Python 3.7+
- Virtual environment (recommended)

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd classic-mechanics
```

2. Create and activate a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

### Usage

1. **Explore the knowledge base** in `knowledge/` for theoretical foundations
2. **Read problem statements** in `problems/lagrange/` (e.g., `euler-lagrange.md`)
3. **Study detailed solutions** in the corresponding solution files
4. **Run verification scripts** to check analytical results:
```bash
python problems/lagrange/euler-lagrange.py
```

## Dependencies

- **SymPy**: Symbolic mathematics library for Python
- Used for symbolic computation, differentiation, and verification of analytical results

## AI Integration

This project uses intelligent indexing for enhanced AI assistance:
- **Knowledge Base Only**: The `.cursorignore` file restricts AI indexing to the `knowledge/` folder
- **Clean Context**: Theoretical foundations are isolated from problem solutions
- **Focused Assistance**: AI can reference theory without contamination from existing solutions

## Contributing

Feel free to add new mechanics problems following the established structure:
1. **Add theory** to `knowledge/` if introducing new concepts
2. **Create problem statements** in appropriate `problems/` subdirectories
3. **Provide detailed solutions** in separate `-solution.md` files
4. **Include Python verification** scripts using SymPy
5. **Add physical interpretations** and insights throughout

## License

This project is for educational purposes in classical mechanics and mathematical physics. 