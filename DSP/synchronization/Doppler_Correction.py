import numpy as np

def doppler_correction(sample_rate, received_samples, doppler_hz):
    
    n = np.arange(len(received_samples))
    phase = 2 * np.pi * doppler_hz * n / sample_rate
    corrected_samples = received_samples * np.exp(-1j * phase)
    return corrected_samples
