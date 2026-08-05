from Transmitter import Transmitter
from ChannelSimulator import Channel
from Receiver import Receiver
from TraceLogger import TraceLogger
from Analyzer import IQanalyzer
#from test_receiver import Receiver

# Version 6.3

##################################################
##################################################
##################################################
def bits_to_bytes(bits):
    bit_string = ''.join(bits)

    usable_length = len(bit_string) - (len(bit_string) % 8)
    bit_string = bit_string[:usable_length]

    return bytes(
        int(bit_string[i:i+8], 2)
        for i in range(0, len(bit_string), 8)
    )

##################################################
##################################################
##################################################


def simul_dsp():
    sample_rate = 20000
    modulation = "QPSK"

    tx = Transmitter(sample_rate, modulation)
    rx = Receiver(sample_rate, modulation)
    #analyzer = IQanalyzer(sample_rate)
    #logger = TraceLogger()

    # -------------------- Transmitter --------------------
    
    tx_result = tx.transmitter()

    #print
    original_data = tx_result["data"]

    print("\n========== ORIGINAL DATA ==========")
    print("Bytes :", original_data)
    print("Hex   :", original_data.hex(" "))
    print("Bits  :", " ".join(f"{byte:08b}" for byte in original_data))

    # ---------------------- Channel ----------------------
    channel = Channel(tx_result["output"])

    channel_result = channel.apply_channel(
        sample_rate=20000,
        doppler_hz=100,
        snr_db=20
    )



    # # #test isi is working
    # # tx = tx_result["output"]
    # # isi = channel_result["isi_samples"]

    # ---------------------- Receiver ---------------------


    rx_result = rx.receiver(
        channel_result["carrier_offset_signal"]
    )  
    # rx_result = rx.receiver(tx_result["output"])

   


    #print
    recovered_bits = rx_result["bits"]

    print("\n========== RECOVERED BITS ==========")
    print("Bits :", "".join(recovered_bits))

    recovered_data = bits_to_bytes(recovered_bits)

    print("\n========== RECOVERED DATA ==========")
    print("Bytes :", recovered_data)
    print("Hex   :", recovered_data.hex(" "))
    print("Bits  :", " ".join(f"{byte:08b}" for byte in recovered_data))


    # print("\nRecovered symbols:")
    # print(rx_result["recovered_symbols"])
    # ---------------------- Analysis ----------------------

    # waterfalls = {
    #     "Transmitter Signal": analyzer.compute_waterfall(tx_result["output"]),

    #     "After Doppler": analyzer.compute_waterfall(channel_result["doppler_rotated_samples"]),
    #     "After Carrier Offset":analyzer.compute_waterfall(channel_result["carrier_offset_signal"]),
    #     "After AWGN": analyzer.compute_waterfall(channel_result["noisy_samples"]),
    #     "After ISI": analyzer.compute_waterfall(channel_result["isi_samples"]),
    #     "After Timing Offset": analyzer.compute_waterfall(channel_result["time_offset_samples"]),

    #     "After Doppler Correction": analyzer.compute_waterfall(rx_result["doppler_correction"]),
    #     "After Carrier Recovery": analyzer.compute_waterfall(rx_result["carrier_recovery"]),
    #    # "After Equalizer": analyzer.compute_waterfall(rx_result["equalized_symbols"]),
    # }

    # analyzer.display_waterfalls(waterfalls)


    # signals = {
    #     "Transmitter Signal": tx_result["output"],

    #     "After Doppler": channel_result["doppler_rotated_samples"],
    #     "After Carrier Offset": channel_result["carrier_offset_signal"],
    #     "After AWGN": channel_result["noisy_samples"],
    #     "After ISI": channel_result["isi_samples"],
    #     "After Timing Offset": channel_result["time_offset_samples"],

    #     "After Doppler Correction": rx_result["doppler_correction"],
    #     "After Carrier Recovery": rx_result["carrier_recovery"],
    #     #"After Equalizer": rx_result["equalized_symbols"],
    # }

    # analyzer.display_eye_diagram(signals)
    # analyzer.display_spectrum(signals)
    # analyzer.display_constellation(signals)





#main
simul_dsp()