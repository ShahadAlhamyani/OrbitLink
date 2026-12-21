import numpy as np


def AdaptiveEqualizer(received_symbols, desired_symbols):

    num_taps = 3

    # Center tap initialization
    weights = np.zeros(num_taps, dtype=complex)
    weights[1] = 1.0

    mu = 0.02

    outputs = []

    for k in range(1, len(received_symbols) - 1):

        # [x[k-1], x[k], x[k+1]]
        window = np.array(
            received_symbols[k-1:k+2],
            dtype=complex
        )

        # Equalizer output
        output = np.dot(
            np.conj(weights),
            window
        )

        desired = desired_symbols[k]

        error = desired - output

        # LMS update
        weights += mu * np.conj(error) * window

        outputs.append(output)

    return np.array(outputs), weights