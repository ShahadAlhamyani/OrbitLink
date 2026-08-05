from scipy.signal import lfilter
from commpy.filters import rrcosfilter

def rrc_filter(symbols):
    upsampled = upsample(symbols, samples_per_symbol=4)

    # Padding for filter settling
    upsampled.extend([0] * 32)

    t, rrc = rrcosfilter(
        N=33, #coefficient
        alpha=0.35,
        Ts=1,
        Fs=4
    )
        #1 because it is FIR not IIR filter
    return lfilter(rrc, 1, upsampled)


def upsample(symbols, samples_per_symbol):
    upsampled = []

    for symbol in symbols:
        upsampled.append(symbol)

        for _ in range(samples_per_symbol - 1):
            upsampled.append(0)

    return upsampled    