import numpy as np


def make_hours() -> list[int]:
    hours = np.arange(0, 22, 3)
    return hours.tolist()
