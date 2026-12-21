import math
import numpy as np


# example
iq_samples = [
    0.20, 0.70, 0.98, 0.82,
    0.25,-0.40,-0.98,-0.85,
   -0.20, 0.45, 0.99, 0.80,
    0.30,-0.35,-0.97,-0.83
]


def linear_interpolation(samples, position):

    #prepare variables
    integer = math.floor(position)
    fraction = position - integer

    # handle the beginning
    if integer < 0:
        current = 0j
        next_sample = samples[0]

    # handle the end
    elif integer + 1 >= len(samples):
        current = samples[-1]
        next_sample = 0j

    else:
        current = samples[integer]
        next_sample = samples[integer + 1]

    # linear interpolation
    return (1 - fraction) * current + fraction * next_sample



def clock_recovery(samples, samples_per_symbol=4):

    gain = 0.002
    mu = 0.0

    pointer = 2
    half = samples_per_symbol // 2

    recovered_samples = []
    debug = []

    while pointer < len(samples):

        # finding fractional position (by mu)
        previous_position = pointer - samples_per_symbol + mu
        middle_position   = pointer - half + mu
        current_position  = pointer + mu

        # pass fractional position to estimate signal values at exact fractional spots
        previous = linear_interpolation(samples, previous_position)
        middle   = linear_interpolation(samples, middle_position)
        current  = linear_interpolation(samples, current_position)

        # Gardner Timing Error Detector
        error = (
            middle.real * (previous.real - current.real)
            +
            middle.imag * (previous.imag - current.imag)
        )
        # error = middle.real * (previous.real - current.real)

        # control where inside the symbol
        mu += gain * error

        # normalization
        if mu >= 0.5:
            pointer += 1
            mu -= 1.0
        elif mu < -0.5:
            pointer -= 1
            mu += 1.0

        # control which symbol
        pointer += samples_per_symbol

        recovered_samples.append(current)

        debug.append({
            "index": len(recovered_samples) - 1,
            "pointer": pointer,
            "mu": mu,
            "current_position": current_position,
            "error": error,
            "current": current
        })

    return recovered_samples, debug



recovered_symbols, debug = clock_recovery(iq_samples)

# print("\n========== FIRST 10 ==========")

# for d in debug[:10]:
#     print(
#         f"RX[{d['index']:02d}] "
#         f"pointer={d['pointer']:3d} "
#         f"mu={d['mu']:+.6f} "
#         f"position={d['current_position']:+.6f} "
#         f"error={d['error']:+.6f}"
#     )

# print("\n========== LAST 10 ==========")

# for d in debug[-10:]:
#     print(
#         f"RX[{d['index']:02d}] "
#         f"pointer={d['pointer']:3d} "
#         f"mu={d['mu']:+.6f} "
#         f"position={d['current_position']:+.6f} "
#         f"error={d['error']:+.6f}"
#     )

# print("\nRecovered:", len(recovered_symbols))

# recovered = clock_recovery(iq_samples)
