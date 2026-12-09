import numpy as np
import math

def cosine_similarity(a: list, b: list) -> float:
    value = 0
    values_a = 0
    values_b = 0

    for i in range(len(a)):
        value += a[i] * b[i]
        values_a += a[i]**2
        values_b += b[i]**2

    value_a = math.sqrt(values_a)
    value_b = math.sqrt(values_b)

    if value_a == 0 or value_b == 0:
        return 0.0

    cosine_value = value / (value_a * value_b)

    return float(cosine_value)