
import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    # Mean
    mean = p

    # Variance
    variance = p * (1 - p)

    # PMF
    pmf_list = []

    for i in range(len(x)):
        if x[i] == 0:
            pmf_list.append(1 - p)
        else:
            pmf_list.append(p)

    return {
        "pmf": pmf_list,
        "mean": mean,
        "variance": variance
    }
