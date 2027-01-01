import math


def average_growth(factors):
    if not factors:
        return 0.0
    return math.exp(sum(math.log(f) for f in factors) / len(factors))