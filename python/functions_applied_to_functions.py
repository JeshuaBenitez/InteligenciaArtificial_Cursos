# Se puede proporcionar funciones como argumentos a otras funciones.
def mult_by_five(x):
    return 5 * x

def call(fn, arg):
    """call fn on arg - llamamos a fn sobre arg"""
    return fn(arg)

def squared_call(fn, arg):
    """call fn on the result of calling fn on arg - llamamos a fn sobre el resultado de la llamada de fn sobre arg"""
    return fn(fn(arg))

print(
    call(mult_by_five, 1),
    squared_call(mult_by_five, 1),
    sep='\n', # '\n' is the newline character - it start a new line - '\n' es el carácter de salto de linea - inicia en una nueva línea
)

def mod_5(x):
    """Return the remainder of x after dividing by 5"""
    return x % 5

print(
    'Which number is biggest?',
    max(100, 51, 14),
    'Which number is the biggest modulo 5?',
    max(100, 51, 14, key=mod_5),
    sep='\n',
)
    