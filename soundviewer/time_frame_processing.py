import numpy as np

def ste(frame_length: int, array: np.ndarray) -> np.ndarray:
    length = len(array) // frame_length
    trimmed = array[:length * frame_length]
    frames = trimmed.reshape(length, frame_length)
    return np.mean(frames ** 2, axis=1)

def volume(frame_length: int, array: np.ndarray) -> np.ndarray:
    return np.sqrt(ste(frame_length, array))