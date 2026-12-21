import numpy as np


def calculate(numbers):
    if len(numbers) != 9:
        raise ValueError("List must contain nine numbers.")

    matrix = np.array(numbers, dtype=float).reshape(3, 3)

    calculations = {
        "mean": [
            matrix.mean(axis=0).tolist(),
            matrix.mean(axis=1).tolist(),
            float(matrix.mean()),
        ],
        "variance": [
            matrix.var(axis=0).tolist(),
            matrix.var(axis=1).tolist(),
            float(matrix.var()),
        ],
        "standard deviation": [
            matrix.std(axis=0).tolist(),
            matrix.std(axis=1).tolist(),
            float(matrix.std()),
        ],
        "max": [
            matrix.max(axis=0).tolist(),
            matrix.max(axis=1).tolist(),
            float(matrix.max()),
        ],
        "min": [
            matrix.min(axis=0).tolist(),
            matrix.min(axis=1).tolist(),
            float(matrix.min()),
        ],
        "sum": [
            matrix.sum(axis=0).tolist(),
            matrix.sum(axis=1).tolist(),
            float(matrix.sum()),
        ],
    }

    # Match integer types for max, min, and sum to the expected example
    int_matrix = np.array(numbers, dtype=int).reshape(3, 3)
    calculations["max"] = [
        int_matrix.max(axis=0).tolist(),
        int_matrix.max(axis=1).tolist(),
        int(int_matrix.max()),
    ]
    calculations["min"] = [
        int_matrix.min(axis=0).tolist(),
        int_matrix.min(axis=1).tolist(),
        int(int_matrix.min()),
    ]
    calculations["sum"] = [
        int_matrix.sum(axis=0).tolist(),
        int_matrix.sum(axis=1).tolist(),
        int(int_matrix.sum()),
    ]

    return calculations
