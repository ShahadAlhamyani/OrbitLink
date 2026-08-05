from StreamReader import read_stream_file
from Modulator import Modulator
from ChannelSimulator import Channel
from Carrier_Recovery import carrier_recovery


def tran (modulation_type = "BPSK"):


    # -------------------- Transmitter --------------------

    data = read_stream_file("hex_stream.txt")
    mod = Modulator(data, modulation_type)
    iq = mod.modulate()


    # ---------------------- Channel ----------------------
    channel = Channel(["iq"])

    channel_result = channel.inject_carrier_offset(
        iq,
        sample_rate=20000,
        carrier_offset=25,
    )


    # ---------------------- Receiver ---------------------

    recovered_signal = carrier_recovery(
            channel_result["carrier_offset_signal"],
            sample_rate=20000,
            modulation=modulation_type
        )


    # ---------------------- Print ------------------------

    print("Original IQ:")
    print(iq[:10])

    print("After Carrier Offset:")
    print(channel_result["carrier_offset_signal"][:10])

    print("After Carrier Recovery:")
    print(recovered_signal[:10])


tran()