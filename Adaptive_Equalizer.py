import math
import numpy as np 

# using LMS

def AdaptiveEqualizer(received_symbols):

    # hypothetical it's from transmitter
    original_symbols = np.array([
        1, -1, 1, 1, -1, 1, -1, -1
    ], dtype=float)

    #whseights = [1.0, 0.5, 0.2]
    weights = np.array([0.0, 1.0, 0.0], dtype=float)

    #it controls the speed of Learning Rate
    mu = 0.02

    outputs = []

    #number of repetitons
    n = min(len(received_symbols)-2, len(original_symbols))

    for k in range(n):

        #Sliding Window
        window = np.array(received_symbols[k:k+3], dtype=complex)

        #Equalized FIR output = w0*x0 + w1*x1 + w2*x2
        output = np.dot(weights, window)
        desired = original_symbols[k]

        # Compute the error between the desired symbol and the Equalizer output.
        error = desired - output 

        #fix and update weights
        delta_weights = mu * error * window
        weights = weights + delta_weights
        
        outputs.append(output)

    return np.array(outputs)    

    # return {
    #     "equalized": outputs,
    #     # "weights": weights
    # }
