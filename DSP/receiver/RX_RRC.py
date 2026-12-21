from scipy.signal import lfilter
from commpy.filters import rrcosfilter

def rrc_filter(samples):

    t, rrc = rrcosfilter(
        N=33, #coefficient
        alpha=0.35,
        Ts=1,
        Fs=4
    )
        #1 because it is FIR not IIR filter
    return lfilter(rrc, 1, samples)

