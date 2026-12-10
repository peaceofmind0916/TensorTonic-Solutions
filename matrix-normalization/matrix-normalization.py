
import numpy as np
import math

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    array = np.array(matrix, dtype=float)

    if axis is None:
        if norm_type == "l1":
            norm = np.sum(np.abs(array))
        elif norm_type == "l2":
            norm = math.sqrt(np.sum(array**2))
        elif norm_type == "max":
            norm = np.max(np.abs(array))
        else:
            raise ValueError("Invalid norm type")

        if norm == 0:
            return array
        return np.round(array / norm, 6)

    elif norm_type == "l1":
        norm = np.sum(np.abs(array), axis=axis, keepdims=True)

    elif norm_type == "l2":
        norm = np.sqrt(np.sum(array**2, axis=axis, keepdims=True))

    elif norm_type == "max":
        norm = np.max(np.abs(array), axis=axis, keepdims=True)

    else:
        raise ValueError("Invalid norm type")

    norm = np.where(norm == 0, 1, norm)

    return np.round(array / norm, 6)
