import numpy as np
from scipy.signal import lfilter


def gmsk_demodulator(iq_samples):

    samples_per_symbol = 4

    # ========================================================
    # 1. Frequency / Phase Discriminator
    # ========================================================

    phase_diff = []

    for n in range(1, len(iq_samples)):

        current = iq_samples[n]
        previous = iq_samples[n - 1]

        diff = np.angle(
            current * np.conj(previous)
        )

        phase_diff.append(diff)

    phase_diff = np.array(phase_diff)

    # ========================================================
    # 2. Low-pass Filtering
    # ========================================================

    window_size = 5

    kernel = np.ones(window_size) / window_size

    filtered_signal = lfilter(
        kernel,
        1.0,
        phase_diff
    )

    # ========================================================
    # 3. Symbol Timing
    # ========================================================

    symbols = []

    start = samples_per_symbol // 2

    for n in range(
        start,
        len(filtered_signal),
        samples_per_symbol
    ):

        symbols.append(
            filtered_signal[n]
        )

    # ========================================================
    # 4. Decision
    # ========================================================

    bits = []

    for symbol in symbols:

        if symbol >= 0:
            bits.append(1)
        else:
            bits.append(0)

    #return np.array(bits)
    return [str(bit) for bit in bits]