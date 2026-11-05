import sympy as sp
from sympy.plotting import plot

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
    return sp.sin(x) #function to be expanded about
#==============================================


def driver():
    """You know what this is"""
    n = N+1
    m = M+1
    P  = sp.Function(f'P^{N}_{M}')(DOMAIN_VAR)
    f = function_generator(DOMAIN_VAR)
    a,b = var_gen(n,m)
    eq = expander(x0, DOMAIN_VAR, n, m, a, b, f).expand()
    sys = table_generator(eq, DOMAIN_VAR, n, m)
    solutions = solver(sys, list(a) + list(b[1:m]))
    sol = symbolic_solution_generator(solutions[0], a, b, n, m)
    sp.pprint(sp.Eq(P,sol))
    print("LaTeX:")
    print(sp.latex(sp.Eq(P,sol)))
    plotter(f, sol,n,m)


def var_gen(n,m):
    """Generates the coeficients of numerator and denomenator polynomials"""
    ays = sp.symbols(f'a:{n}') 
    bs = sp.symbols(f'b:{m+1}') 
    return ays, bs



def expander(start, x, n, m, ays, bs, f):
    """handles the polynomial multiplication"""
    order = n+m-1
    s = f.series(x, start, order)
    s = s.removeO()
    numerator = 0
    denomenator = 0
    for i in range(n):
        numerator += ays[i]*x**i
    for i in range(m):
        bs[i]*x**i
        denomenator += bs[i]*x**i
    return sp.Eq(numerator,denomenator*s).subs(bs[0],1)



def table_generator(eq, x, n, m):
    """Generates the system of equations"""
    lhs = sp.expand(eq.lhs)
    rhs = sp.expand(eq.rhs)
    eqns = dict()
    for i in range(n + m - 1):
        eqns[x**i] = (lhs.coeff(x, i), rhs.coeff(x, i))
    return eqns


def solver(eq, unknowns):
    """Handles solving the system of equations"""
    rh = []
    for eqn in eq.values():
        rh.append(eqn[0]-eqn[1])
    solutions = sp.solve(rh, unknowns, dict=True)
    return solutions



def symbolic_solution_generator(solutions, ays, bs, n, m):
    """Returns the Pade expansion in symbolic form"""
    numerator = 0
    denom = 1 # b0 = 1
    for i in range(n):
        numerator += ays[i]*x**i
    for i in range(1, m):
        denom += bs[i]*x**i
    return (numerator/denom).subs(solutions)

def plotter(f, sol,m,n):
    """Handles plotting of function and its padé approximation. WARNING: if there are other symbolic values other than the variable of expansion, you need to specify a numerical value with 'f.subs{var,value}' before passing it to the plotter"""
    p1 = plot(f,(x, RANGE[0], RANGE[1]),legend=True, show=False)
    p2 = plot(sol,(x, RANGE[0], RANGE[1]),legend=True, show=False)
    p3 = plot(f.series(x, x0, m+n+1).removeO(),(x, RANGE[0], RANGE[1]),legend=True, show=False)
    p1.append(p2[0])
    p1.append(p3[0])
    p1.show()

if __name__ == "__main__":
    driver()