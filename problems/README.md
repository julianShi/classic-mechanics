## Classical Mechanics Problems and Solutions

Here you will find a collection of mathematical and physics problems to solve. Before attempting a problem, you may consult reference materials in the `knowledge/` directory.

**Guidelines for Solving Problems:**

- If is necessary, you can use the symbolic computation library [Sympy](https://www.sympy.org/) in Python, which is already installed in this virtual environment.
- If you use Sympy, translate the mathematical statements into Sympy syntax for calculation and manipulation.
- If you use Sympy, interpret and present your Sympy results using LaTeX notation for clarity and precision in your Markdown answers.
- If the Sympy solution does not meet your expectation, exam your solution. 
- For every problem, create:
  - A Python script (e.g., `problem-name.py`) containing your Sympy code in supporting your calculations **only if complex symbolic calculation is wanted**. If you need to create more than one Python script, please append sequencial numbers like `problem-name-1.py`, `problem-name-2.py` etc to your Python files. 
  - A Markdown file (e.g., `problem-name.md`) with your solution, explanations, and LaTeX-formatted mathematics.
- Use consistent filenames for both the script and the Markdown answer, matching the problem's name.

## Example Problems
The Python solution `problems/lagrange/euler-lagrange.py` and human-readable Markdown solution `problems/lagrange/euler-lagrange-solution.md` for the problem `problems/lagrange/euler-lagrange.py` are already in this repo. They are examples for your reference. You do not need to solve `problems/lagrange/euler-lagrange.py`. 
You can start playing from the `problems/lagrange/hemisphere-slider.md` problem. 

- **Spring Pendulum** (`problems/lagrange/euler-lagrange*`)
  - Two-dimensional spring pendulum with coupled radial and angular motion
  - Derives equations of motion using Euler-Lagrange formalism
  - Analyzes centrifugal forces, spring restoring forces, and gravitational effects
  - Demonstrates coupling between radial oscillation and pendular motion

- **Hemisphere Slider** (`problems/lagrange/hemisphere-slider.md`)
  - New problem exploring motion on curved surfaces
  - Additional Lagrangian mechanics application

Happy problem solving!