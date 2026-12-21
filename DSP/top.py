from transmitter.Transmitter import Transmitter
from channel.ChannelSimulator import Channel
from receiver.Receiver import Receiver
from analysis.report import print_iq_report
from analysis.Analyzer import IQanalyzer
from analysis.compare import compare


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
    analyzer = IQanalyzer(sample_rate)

    
    # -------------------- Transmitter --------------------
    
    tx_result = tx.transmitter()
    
    original_data = tx_result["data"]

    # ---------------------- Channel ----------------------
    
    channel = Channel(tx_result["output"])

    channel_result = channel.apply_channel(
        sample_rate=20000,
        doppler_hz=100,
        snr_db=20
    )

    # ---------------------- Receiver ---------------------

    rx_result = rx.receiver(
        channel_result["time_offset_samples"]
    )  

    recovered_bits = rx_result["bits"]
    recovered_data = bits_to_bytes(recovered_bits)
    
    # ---------------------- Compare -----------------------
    compare (original_data,recovered_data)


    # ---------------------- Report ------------------------
    print_iq_report("TX - Data", tx_result["data"])
    print_iq_report("TX - Modulation", tx_result["iq"])
    print_iq_report("TX - RRC Filter", tx_result["output"])

    print_iq_report("Channel - Doppler", channel_result["doppler_rotated_samples"])
    print_iq_report("Channel - ISI", channel_result["isi_samples"])
    print_iq_report("Channel - Carrier Offset", channel_result["carrier_offset_signal"])
    print_iq_report("Channel - Time Offset", channel_result["time_offset_samples"])
        

    print_iq_report("RX - Carrier Recovery", rx_result["carrier_recovery"])
    print_iq_report("RX - RRC Filter", rx_result["filtered_signal"])
    print_iq_report("RX - Clock Recovery", rx_result["recovered_symbols"])
    print_iq_report("RX - Demodulation", rx_result["bits"])

    
    # ---------------------- Analysis ----------------------

    waterfalls = {
        "Transmitter Signal": analyzer.compute_waterfall(tx_result["output"]),

        "After Doppler": analyzer.compute_waterfall(channel_result["doppler_rotated_samples"]),
        "After Carrier Offset":analyzer.compute_waterfall(channel_result["carrier_offset_signal"]),
    #     "After AWGN": analyzer.compute_waterfall(channel_result["noisy_samples"]),
        "After ISI": analyzer.compute_waterfall(channel_result["isi_samples"]),
        "After Timing Offset": analyzer.compute_waterfall(channel_result["time_offset_samples"]),

        "After Carrier Recovery": analyzer.compute_waterfall(rx_result["carrier_recovery"]),
    #    # "After Equalizer": analyzer.compute_waterfall(rx_result["equalized_symbols"]),
    }

    # analyzer.display_waterfalls(waterfalls)


    signals = {
        "Transmitter Signal": tx_result["output"],

        "After Doppler": channel_result["doppler_rotated_samples"],
        "After Carrier Offset": channel_result["carrier_offset_signal"],
    #     "After AWGN": channel_result["noisy_samples"],
        "After ISI": channel_result["isi_samples"],
        "After Timing Offset": channel_result["time_offset_samples"],

        "After Carrier Recovery": rx_result["carrier_recovery"],
    #     #"After Equalizer": rx_result["equalized_symbols"],
    }

    # analyzer.display_eye_diagram(signals)
    # analyzer.display_spectrum(signals)
    # analyzer.display_constellation(signals)





#main
simul_dsp()