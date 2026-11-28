# Symbolic Padé Approximant
A SymPy script and notebook that compute the [N/M] Padé approximant of a function symbolically, print it, and plot it against the original function and its Taylor polynomial.

https://github.com/JonahCooke/pade-approximant

## Background
My APPM 4600 professor offered extra credit for a symbolic Padé approximator, and being intimately familiar with SymPy I jumped at the chance. Since SymPy also doesn't natively have one, I figured I'd share the code!

A Padé expansion is similar to a Taylor expansion, in fact it is built from one, but has a few advantages. Namely, it may be convergent in instances that a Taylor series is not, and it is also more tunable, as you are able to specify the order of the numerator and denominator of the resultant rational.

## Requirements
Built in Python 3, and the SymPy package is required.

Plotting also needs matplotlib. Without it SymPy falls back to a text plotter that can only draw one curve, so `pade.py` prints the result and then stops with an error when it tries to plot.

The notebook (`pade.ipynb`) also needs Jupyter. It was last run with Python 3.14.7, SymPy 1.14.0 and matplotlib 3.11.2.

```bash
pip install sympy matplotlib
pip install jupyter   # only for the notebook
```

## Usage
The code is designed to be used by people unfamiliar with SymPy, and includes a variety of commented-out variable definitions. To run it, one need only create the variable using the syntax of one of the definitions, set the numerator and denominator orders (`N` and `M`), choose the output variable (`DOMAIN_VAR`), pick a point to expand about (`x0`), specify a plot range (`RANGE`), and define the function to be expanded.

```python
#=================User inputs==================
#Define variables in function 
from sympy.abc import x,y,z # add in single value alphabetic variables here
#r_0 = sp.Symbol(r'r_0', real=True, positive=True) #specify special variables here
#r_0, x_p = sp.symbols(r'r_0 \dot{x}') #specify multiple special variables here
#f = sp.Function('f')(x) # specify symbolic function names like this

N = 5           #Order of numerator
M = 4           #Order of denomenator
DOMAIN_VAR = x  #Sets the main variable (needs to be specified for expansion handling)
x0 = 0          #Point expanison is about

RANGE = (0,7)  #plot range
def function_generator(x):
    """
    Generates function, use x as the main variable of this function and use 'DOMAIN_VAR' as the one you want for the output
    """
    return sp.sin(x) #function to be expanded
#==============================================  
```

Script: edit the inputs at the top of `pade.py`, then run

```bash
python pade.py
```

Notebook: open `pade.ipynb` in Jupyter, set the inputs in its third and fourth cells, and run all cells.

## Results
`pade.py` outputs the approximant in a semi-readable form in the terminal, and `pade.ipynb` renders it as LaTeX; both also print a copyable, unrendered LaTeX string.
Both also use SymPy's own plotting to plot the original function, its Taylor polynomial and its Padé approximant.

Example output for the [5/4] approximant of sin(x) about 0 (the inputs above):

$$P^{5}_{4}(x) = \frac{\frac{551 x^{5}}{166320} - \frac{53 x^{3}}{396} + x}{\frac{5 x^{4}}{11088} + \frac{13 x^{2}}{396} + 1}$$

LaTeX:
```latex
P^{5}_{4}{\left(x \right)} = \frac{\frac{551 x^{5}}{166320} - \frac{53 x^{3}}{396} + x}{\frac{5 x^{4}}{11088} + \frac{13 x^{2}}{396} + 1}
```

![Plot of sin(x), its [5/4] Padé approximant and its Taylor polynomial on 0 to 7](image.png)

## Project layout
| File | What it does |
|---|---|
| `pade.py` | The script: user inputs at the top; prints the approximant (pretty-printed and as LaTeX) and plots it with the function and its Taylor polynomial. |
| `pade.ipynb` | The same code as a notebook, rendering the approximant as LaTeX. |
| `image.png` | The example plot shown above. |
| `.vscode/ltex.dictionary.en-US.txt` | Spell-checker word list for the editor. |

## Contact
Open an issue here or find me on GitHub: [JonahCooke](https://github.com/JonahCooke).

## AI usage disclosure
The structure and writing of the code is mine. What Claude did:

* Assisted with file management and copied my notebook edits into `pade.py`.
* Fixed a syntax error in the notebook's plot range and re-ran the notebook.
* Extracted this code's commits from a larger private repo and relabeled the commits.
* Created the general structure of this README and wrote parts of it (requirements, run commands, project layout, contact), plus formatting and consistency edits.
* While helping me write this README, noticed a bug that computed the Taylor polynomial to a higher order than the Padé approximant.
