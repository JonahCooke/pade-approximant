# Title
https://github.com/JonahCooke/pade-approximant

## Background
My APPM4600 professor offered extra credit for a symbolic Padé approximator and being intimately familiar with SYMPY I jumped at the chance. Since SYMPY also doesn't natively have one I figured I'd share the code!

A Padé expansion is similar to a Taylor expansion, in fact it is built from one, but has a few advantages. Namely, it may be convergent in instances that a Taylor series is not, it is also more tunable as you are able to specify the order of the numerator and denominator of the resultant rational.

## Requirements
Built in python 3, and the SYMPY package is required.

## Usage
The code is designed to be used by people unfamiliar with SYMPY, and includes a variety of commented out variable definitions. To run one need only, create the variable using the syntax of one of the definitions, set the numerator and denominator orders (specifying N&M), choose the output variable (DOMAIN_VAR=___), pic a point to expand about and then specify a plot range, and define the function to be expanded and run.


```
#=================User inputs==================
#Define variables in function 
from sympy.abc import x,y,z # add in single value alphabetic variables here
#r_0 = sp.Symbol(r'r_0', real=True, positive=True) #specify special variables here
#r_0, x_p = sp.symbols(r'r_0 \dot{x}') #specify multiple special variables here
#f = sp.Function('f')(x) # specify symbolic function names like this

N = 3           #Order of numerator
M = 3           #Order of denomenator
DOMAIN_VAR = x  #Sets the main variable (needs to be specified for expansion handling)
x0 = 0          #Point expanison is about

RANGE = (0,5)  #plot range
def function_generator(x):
    """
    Generates function, use x as the main variable of this function and use 'DOMAIN_VAR' as the one you want for the output
    """
    return sp.sin(x) #function to be expanded
#==============================================  
```


## Results
 The pade.py will output the math in a semi-readable form in the terminal, and the pade.ipynb will output the math in rendered latex, both will generate a copyable unrendered latex form as well.  
The code will also use SYMPY's own plotting mechanism to plot the original function the Taylor expansion and the Pade expansion.

Example notebook output:  

  $\displaystyle P^{5}_{4}{\left(x \right)} = \frac{\frac{551 x^{5}}{166320} - \frac{53 x^{3}}{396} + x}{\frac{5 x^{4}}{11088} + \frac{13 x^{2}}{396} + 1}$

LaTeX:
P^{5}_{4}{\left(x \right)} = \frac{\frac{551 x^{5}}{166320} - \frac{53 x^{3}}{396} + x}{\frac{5 x^{4}}{11088} + \frac{13 x^{2}}{396} + 1}

![alt text](image.png)
## Method

## Project layout

## License

## Contact
