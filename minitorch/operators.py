"""Collection of the core mathematical operators used throughout the code base."""

import math

# ## Task 0.1
from typing import Callable, Iterable

#
# Implementation of a prelude of elementary functions.


# Mathematical functions:
# - mul
def mul(x: float, y: float) -> float:
    """Multiply two floats."""
    return x * y


# - id
def id(x: float) -> float:
    """Returns same float."""
    return x


# - add
def add(x: float, y: float) -> float:
    """Adds two floats."""
    return x + y


# - neg
def neg(x: float) -> float:
    """Flips the sign of the float."""
    return -x


# - lt
def lt(x: float, y: float) -> bool:
    """Tells if x is less than y or not."""
    return x < y


# - eq
def eq(x: float, y: float) -> bool:
    """Tells if x is equal to y or not."""
    return x == y


# - max
def max(x: float, y: float) -> float:
    """Outputs the maximum out of the two floats."""
    return x if x >= y else y


# - is_close
def is_close(x: float, y: float) -> bool:
    """Tells if x and y are numerically close to equal."""
    return abs(x - y) < 1e-2


# - sigmoid
def sigmoid(x: float) -> float:
    """Returns the sigmoid value of the float."""
    return 1.0 / (1.0 + math.exp(-x)) if x >= 0 else math.exp(x) / (1.0 + math.exp(x))


# - relu
def relu(x: float) -> float:
    """Returns back 0 for negative float and the float itself if positive."""
    return x if x > 0 else 0.0


# - log
def log(x: float) -> float:
    """Returns the logarithmic vale of the float."""
    return math.log(x)


# - exp
def exp(x: float) -> float:
    """Returns value of e raised to x."""
    return math.exp(x)


# - log_back
def log_back(x: float, d: float) -> float:
    """Compute the derivative of log(x) times a second argument d."""
    return d / x


# - inv
def inv(x: float) -> float:
    """Computes the inverse of argument x."""
    return 1.0 / x


# - inv_back
def inv_back(x: float, d: float) -> float:
    """Compute the derivatve of 1 / x times a second argument d."""
    return -d / x**2


# - relu_back
def relu_back(x: float, d: float) -> float:
    """Compute the derivaitve of ReLU times a second argument d."""
    return d if x > 0 else 0.0


#
# For sigmoid calculate as:
# $f(x) =  \frac{1.0}{(1.0 + e^{-x})}$ if x >=0 else $\frac{e^x}{(1.0 + e^{x})}$
# For is_close:
# $f(x) = |x - y| < 1e-2$


# TODO: Implement for Task 0.1.


# ## Task 0.3

# Small practice library of elementary higher-order functions.

# Implement the following core functions


# - map
def map(
    fn: Callable[[float], float],
) -> Callable[[Iterable[float]], Iterable[float]]:
    """Return a function that applies fn to each element of an iterable."""

    def new_fn(ls: Iterable[float]) -> Iterable[float]:
        new_ls = []
        for val in ls:
            new_ls.append(fn(val))
        return new_ls

    return new_fn


# - zipWith
def zipWith(
    fn: Callable[[float, float], float],
) -> Callable[[Iterable[float], Iterable[float]], Iterable[float]]:
    """Return a function that combines two iterables element-wise using fn."""

    def any_fn(ls1: Iterable[float], ls2: Iterable[float]) -> Iterable[float]:
        new_ls = []
        for x, y in zip(ls1, ls2):
            new_ls.append(fn(x, y))
        return new_ls

    return any_fn


# - reduce
def reduce(
    fn: Callable[[float, float], float], start: float
) -> Callable[[Iterable[float]], float]:
    """Return a function that reduces an iterable to a single value using fn."""

    def apply(ls: Iterable[float]) -> float:
        acc = start
        for x in ls:
            acc = fn(acc, x)
        return acc

    return apply


# Use these to implement


# - negList : negate a list
def negList(ls: Iterable[float]) -> Iterable[float]:
    """Negate all elements in a list."""
    negator = map(neg)
    return negator(ls)


# - addLists : add two lists together
def addLists(ls1: Iterable[float], ls2: Iterable[float]) -> Iterable[float]:
    """Add corresponding elements from two lists."""
    adder = zipWith(add)
    return adder(ls1, ls2)


# - sum: sum lists
def sum(ls: Iterable[float]) -> float:
    """Sum all elements in a list."""
    summer = reduce(add, 0.0)
    return summer(ls)


# - prod: take the product of lists
def prod(ls: Iterable[float]) -> float:
    """Compute the product of all elements in a list."""
    multiplier = reduce(mul, 1.0)
    return multiplier(ls)


# TODO: Implement for Task 0.3.
