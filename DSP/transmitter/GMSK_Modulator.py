import numpy as np
from scipy.signal import lfilter


def gaussian_filter(signal, bt=0.3, samples_per_symbol=4):

    span = 4

    t = np.linspace(
        -span / 2,
        span / 2,
        span * samples_per_symbol + 1
    )

    alpha = np.sqrt(np.log(2)) / bt

    h = np.exp(-(alpha * t) ** 2)

    h = h / np.sum(h)

    filtered_signal = lfilter(h, 1.0, signal)

    return filtered_signal


def gmsk_modulator(bits):

    # Parameters
    h = 0.5
    symbol_rate = 10
    samples_per_symbol = 4

    sample_rate = symbol_rate * samples_per_symbol


    # ------------------------------------------------
    # 1. NRZ Mapping
    # ------------------------------------------------

    nrz = []

    for bit in bits:

        if bit == 1:
            nrz.append(1)

        else:
            nrz.append(-1)


    # ------------------------------------------------
    # 2. Upsampling
    # ------------------------------------------------

    nrz_upsampled = []

    for symbol in nrz:

        for sample in range(samples_per_symbol):

            nrz_upsampled.append(symbol)


    # ------------------------------------------------
    # 3. Gaussian Filter
    # ------------------------------------------------

    filtered_signal = gaussian_filter(
        nrz_upsampled,
        bt=0.3,
        samples_per_symbol=samples_per_symbol
    )


    # ------------------------------------------------
    # 4. Frequency Deviation
    # ------------------------------------------------

    # the amount of change of frequency around the carrier wave
    delta_f = h * symbol_rate / 2

    frequency = []

    for sample in filtered_signal:

        current_frequency = delta_f * sample

        frequency.append(current_frequency)


    # ------------------------------------------------
    # 5. Phase Integration
    # ------------------------------------------------

    phase = 0.0

    phase_samples = []

    for current_frequency in frequency:

        phase_change = (
            2 * np.pi * current_frequency / sample_rate
        )

        phase = phase + phase_change

        phase_samples.append(phase)


    # ------------------------------------------------
    # 6. Complex Exponential
    # ------------------------------------------------

    iq_samples = []

    for current_phase in phase_samples:

        i = np.cos(current_phase)
        q = np.sin(current_phase)

        iq_sample = complex(i, q)

        iq_samples.append(iq_sample)


    return iq_samples