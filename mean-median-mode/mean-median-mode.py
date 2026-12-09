from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """

    # MEAN
    mean_sum = 0
    for i in range(len(x)):
        mean_sum += x[i]

    mean = mean_sum / len(x)

    # MEDIAN
    sorted_x = sorted(x)
    n = len(x)

    if n % 2 == 0:
        median = (sorted_x[n//2 - 1] + sorted_x[n//2]) / 2
    else:
        median = sorted_x[n//2]

    # MODE
    counts = Counter(x)
    mode = counts.most_common(1)[0][0]

    return {
        "mean": mean,
        "median": median,
        "mode": mode
    }