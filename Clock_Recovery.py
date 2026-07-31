import math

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

    gain = 0.02
    mu = 0.0

    pointer = samples_per_symbol
    half = samples_per_symbol // 2

    recovered_samples = []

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
        # error = middle * (previous - current)
        
        error = (
        middle.real * (previous.real - current.real) +
        middle.imag * (previous.imag - current.imag)
        )

        # control where inside the symbol
        mu += gain * error

        recovered_samples.append(current)

        # control which symbol 
        pointer += samples_per_symbol
        
        # print(f"""
        # Pointer      = {pointer}
        # Mu           = {mu:.5f}

        # Previous Pos = {previous_position:.3f}
        # Middle Pos   = {middle_position:.3f}
        # Current Pos  = {current_position:.3f}

        # Previous     = {previous:.3f}
        # Middle       = {middle:.3f}
        # Current      = {current:.3f}

        # Error        = {error:.5f}
        # ----------------------------------------
        # """)

    return recovered_samples


recovered = clock_recovery(iq_samples)

# print("\nRecovered Samples:")
# print(recovered)