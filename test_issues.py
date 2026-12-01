import os            # unused import
import sys           # unused import

def f(x):
    unused = 1       # unused variable
    if x == None:    # should use "is None"
        return 1
    return 2
    print("never")   # unreachable code

def g(items=[]):     # mutable default argument
    items.append(1)
    return items
