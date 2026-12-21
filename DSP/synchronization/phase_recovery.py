import numpy as np


def phase_recovery(received_symbols, known_preamble_symbols):

    received_symbols = np.asarray(
        received_symbols,
        dtype=complex
    )

    known_preamble_symbols = np.asarray(
        known_preamble_symbols,
        dtype=complex
    )

    # Take the received symbols that correspond
    # to the known preamble
    received_preamble = received_symbols[
        :len(known_preamble_symbols)
    ]

    # Estimate constant phase difference
    phase_error = np.angle(
        np.sum(
            received_preamble *
            np.conj(known_preamble_symbols)
        )
    )

    # Correct phase
    corrected_symbols = (
        received_symbols *
        np.exp(-1j * phase_error)
    )

    print("Estimated phase error:", phase_error)

    return corrected_symbols