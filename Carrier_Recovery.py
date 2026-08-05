import numpy as np


def carrier_recovery(iq_samples, sample_rate, modulation="BPSK"):

    iq_samples = np.asarray(iq_samples, dtype=complex)

    # -------------------------------------------------
    # 1. Select M-th power according to modulation
    # -------------------------------------------------

    if modulation == "BPSK":
        M = 2

    elif modulation == "QPSK":
        M = 4

    else:
        raise ValueError("Only BPSK and QPSK are supported")

    # -------------------------------------------------
    # 2. Remove the modulation
    # -------------------------------------------------

    powered = iq_samples ** M

    # -------------------------------------------------
    # 3. Estimate carrier frequency
    # -------------------------------------------------

    phase_difference = (
        powered[1:] * np.conj(powered[:-1])
    )

    phase_increment = np.angle(
        np.mean(phase_difference)
    )

    # Because the signal was raised to M-th power
    estimated_frequency = phase_increment / M

    print("Carrier Recovery estimated frequency:",
      estimated_frequency * sample_rate / (2 * np.pi))

    # -------------------------------------------------
    # 4. Generate accumulated correction phase
    # -------------------------------------------------

    n = np.arange(len(iq_samples))

    correction_phase = estimated_frequency * n

    # -------------------------------------------------
    # 5. Correct carrier frequency offset
    # -------------------------------------------------

    corrected_iq = (
        iq_samples *
        np.exp(-1j * correction_phase)
    )

    return corrected_iq