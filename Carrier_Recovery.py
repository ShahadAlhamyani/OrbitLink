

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
    # 2. Remove the modulation (Safe normalization)
    # -------------------------------------------------
    
    # the phase calculation should be based on sample direction not amplitude

    # so this part gives u the (Phase therefore Direction) not Phase and Amplitude cause it could affect the result
    mag = np.abs(iq_samples)
    safe_mag = np.where(mag == 0, 1e-12, mag)
    normalized_iq = iq_samples / safe_mag
   
    powered = normalized_iq ** M

    # -------------------------------------------------
    # 3. Estimate carrier frequency from normalized phase direction
    # -------------------------------------------------

    phase_difference = (
        powered[1:] * np.conj(powered[:-1])
    )

    avg_phase_diff = np.sum(phase_difference)

    phase_increment = np.angle(avg_phase_diff)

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

    # -------------------------------------------------
    # 6. Correct residual phase offset
    # -------------------------------------------------

    corr_mag = np.abs(corrected_iq)
    safe_corr_mag = np.where(corr_mag == 0, 1e-12, corr_mag)
    norm_corrected = corrected_iq / safe_corr_mag

    if modulation == "BPSK":
        # Standard M-th power phase alignment for BPSK
        residual_phase = np.angle(np.mean(norm_corrected ** M)) / M
        corrected_iq = corrected_iq * np.exp(-1j * residual_phase)

    elif modulation == "QPSK":
        # Decision-Directed Phase Alignment for QPSK (Slices to nearest QPSK constellation point)
        # Force the initial preamble symbols to align with I/Q axes
        constellation_angles = np.angle(norm_corrected)
        
        # QPSK ideal angles are odd multiples of pi/4 (+/- pi/4, +/- 3pi/4)
        target_angles = np.round((constellation_angles - np.pi/4) / (np.pi/2)) * (np.pi/2) + np.pi/4
        phase_errors = constellation_angles - target_angles
        
        # Mean phase error across strong symbols
        mean_phase_error = np.mean(phase_errors)
        corrected_iq = corrected_iq * np.exp(-1j * mean_phase_error)

    return corrected_iq