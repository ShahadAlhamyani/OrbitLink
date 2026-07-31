import numpy as np


def carrier_recovery(rotated_iq):

    Kp = 0.1
    Ki = 0.001

    phase = 0.0
    freq = 0.0

    corrected_iq = []

    #using Costas Loop
    for n in range(len(rotated_iq)):

        # NCO
        nco = np.exp(-1j * phase)

        # Mixer
        mixed = rotated_iq[n] * nco

        # I/Q
        I = mixed.real
        Q = mixed.imag

        # Phase Detector
        error = I * np.sign(Q) - Q * np.sign(I)

        # PI Loop Filter
        freq += Ki * error
        correction = Kp * error + freq

        # Update phase
        phase += correction

        # Save corrected sample
        corrected_iq.append(mixed)

    return np.array(corrected_iq)