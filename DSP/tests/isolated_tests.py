from pathlib import Path

DSP_ROOT = Path(__file__).resolve().parents[1]

import numpy as np

from channel.ChannelSimulator import Channel
from synchronization.Clock_Recovery import clock_recovery
from transmitter.Transmitter import Transmitter
from receiver.RX_RRC import rrc_filter
from receiver.Demodulator import Demodulator
from transmitter.Modulator import Modulator
from utilities.StreamReader import read_stream_file


def bits_to_bytes(bits):

    # Make sure length is multiple of 8
    usable_length = (len(bits) // 8) * 8

    bits = bits[:usable_length]

    data = bytearray()

    for i in range(0, usable_length, 8):

        byte_bits = bits[i:i + 8]

        value = int("".join(map(str, byte_bits)), 2)

        data.append(value)

    return bytes(data)


def tran(modulation_type="BPSK"):

    # =====================================================
    # 1. Read Original Data
    # =====================================================

    data = read_stream_file(str(DSP_ROOT / "data" / "hex_stream.txt"))

    print("\n========== ORIGINAL DATA ==========")

    print("Bytes :", data)
    print(
        "Hex   :",
        data.hex(" ")
    )

    original_bits = [
        int(bit)
        for byte in data
        for bit in f"{byte:08b}"
    ]

    print(
        "Bits  :",
        " ".join(
            f"{byte:08b}"
            for byte in data
        )
    )

    # =====================================================
    # 2. Original Symbols
    # =====================================================

    mod = Modulator(
        data,
        modulation_type
    )

    original_symbols = mod.modulate()

    # =====================================================
    # 3. Transmitter
    # =====================================================

    tx = Transmitter(
        sample_rate=20000,
        modulation_type=modulation_type
    )

    tx_result = tx.transmitter()

    tx_signal = tx_result["output"]

    # =====================================================
    # 4. Channel - Timing Offset ONLY
    # =====================================================

    channel = Channel(tx_signal)

    channel_result = channel.inject_timing_offset(
        tx_signal,
        offset=0.3
    )

    timing_offset_signal = (
        channel_result["time_offset_samples"]
    )

    # =====================================================
    # 5. Receiver - Matched Filter
    # =====================================================

    if modulation_type in ("BPSK", "QPSK"):

        rx_rrc = rrc_filter(
            timing_offset_signal
        )

        # RRC filter delay
        filtered_signal = rx_rrc[32:]

    else:

        filtered_signal = timing_offset_signal

#     # =====================================================
#     # 6. Gardner Clock Recovery
#     # =====================================================

#     recovered_symbols = clock_recovery(
#         filtered_signal,
#         4
#     )

#     recovered_symbols = np.asarray(
#         recovered_symbols
#     )

#     # =====================================================
#     # 7. Remove Gardner One-Symbol Latency
#     # =====================================================

#     # Gardner starts from pointer = samples_per_symbol,
#     # therefore the first recovered symbol corresponds
#     # to Original Symbol #1.

#     recovered_symbols = recovered_symbols

#     # Align original symbols with recovered symbols
#     original_symbols_aligned = np.asarray(
#         original_symbols
#     )[1:]

#     n = min(
#         len(original_symbols_aligned),
#         len(recovered_symbols)
#     )

#     original_symbols_aligned = (
#         original_symbols_aligned[:n]
#     )

#     recovered_symbols = (
#         recovered_symbols[:n]
#     )

    

#     # =====================================================
#     # 8. Symbol Comparison
#     # =====================================================

#     original_decisions = np.sign(
#         np.real(original_symbols_aligned)
#     )

#     recovered_decisions = np.sign(
#         np.real(recovered_symbols)
#     )

#     symbol_errors = np.sum(
#         original_decisions != recovered_decisions
#     )

#     symbol_error_rate = (
#         symbol_errors / n
#         if n > 0
#         else 1
#     )

#     # =====================================================
#     # 9. Demodulation
#     # =====================================================

#     demod = Demodulator(
#         recovered_symbols,
#         modulation_type
#     )

#     recovered_bits = demod.demodulate()

#     recovered_bits = [
#         int(bit)
#         for bit in recovered_bits
#     ]

#     # =====================================================
#     # 10. Convert Recovered Bits → Bytes
#     # =====================================================

#     recovered_data = bits_to_bytes(
#         recovered_bits
#     )

#     # =====================================================
#     # 11. Print Results
#     # =====================================================

#     print("\n========== TIMING OFFSET TEST ==========")

#     print("\nTiming Offset:")
#     print("0.3 samples")

#     print("\nOriginal Symbol Count:")
#     print(len(original_symbols))

#     print("\nRecovered Symbol Count:")
#     print(len(recovered_symbols))

#     print("\nSymbol Errors:")
#     print(symbol_errors)

#     print("\nSymbol Error Rate:")
#     print(symbol_error_rate)

#     # -----------------------------------------------------

#     print("\n========== RECOVERED DATA ==========")

#     print("Bits  :")

#     print(
#         " ".join(
#             f"{byte:08b}"
#             for byte in recovered_data
#         )
#     )

#     print("\nBytes :")
#     print(recovered_data)

#     print("\nHex   :")
#     print(
#         recovered_data.hex(" ")
#     )

#     # -----------------------------------------------------

#     print("\n========== COMPARISON ==========")

#     print(
#         "Original Hex :",
#         data.hex(" ")
#     )

#     print(
#         "Recovered Hex:",
#         recovered_data.hex(" ")
#     )

#     if data == recovered_data:

#         print(
#             "\n✅ ORIGINAL DATA == RECOVERED DATA"
#         )

#         print(
#             "✅ VERSION 2 VERIFIED"
#         )

#     else:

#         print(
#             "\n❌ ORIGINAL DATA != RECOVERED DATA"
#         )

#         print(
#             "❌ VERSION 2 NOT VERIFIED"
#         )

#     print(
#         "\n===================================="
#     )



#     print("\nFirst Original Decisions:")
#     print(np.sign(np.real(original_symbols[:10])))

#     print("\nFirst Recovered Decisions:")
#     print(np.sign(np.real(recovered_symbols[:10])))

#     print("\nLast Original Decisions:")
#     print(np.sign(np.real(original_symbols[-10:])))

#     print("\nLast Recovered Decisions:")
#     print(np.sign(np.real(recovered_symbols[-10:])))
#     print("RRC output length:", len(rx_rrc))
#     print("Gardner input length:", len(filtered_signal))
#     print("Expected symbols:", 80)
#     print("Recovered symbols:", len(recovered_symbols))



    # =====================================================
    # 6. Gardner Clock Recovery
    # =====================================================

    recovered_symbols, gardner_debug = clock_recovery(
        filtered_signal,
        4
    )

    recovered_symbols = np.asarray(
        recovered_symbols
    )

    # =====================================================
    # 7. Align Original and Recovered Symbols
    # =====================================================

    original_symbols_array = np.asarray(
        original_symbols
    )

    n = min(
        len(original_symbols_array),
        len(recovered_symbols)
    )

    original_symbols_aligned = (
        original_symbols_array[:n]
    )

    recovered_symbols_aligned = (
        recovered_symbols[:n]
    )

    # =====================================================
    # 8. Symbol Comparison
    # =====================================================

    original_decisions = np.sign(
        np.real(original_symbols_aligned)
    )

    recovered_decisions = np.sign(
        np.real(recovered_symbols_aligned)
    )

    symbol_errors = np.sum(
        original_decisions != recovered_decisions
    )

    symbol_error_rate = (
        symbol_errors / n
        if n > 0
        else 1
    )

    # =====================================================
    # 9. Demodulation
    # =====================================================

    demod = Demodulator(
        recovered_symbols,
        modulation_type
    )

    recovered_bits = demod.demodulate()

    recovered_bits = [
        int(bit)
        for bit in recovered_bits
    ]

    # =====================================================
    # 10. Convert Recovered Bits → Bytes
    # =====================================================

    recovered_data = bits_to_bytes(
        recovered_bits
    )

    # =====================================================
    # 11. Print Results
    # =====================================================

    print("\n========== TIMING OFFSET TEST ==========")

    print("\nTiming Offset:")
    print("0.3 samples")

    print("\nOriginal Symbol Count:")
    print(len(original_symbols))

    print("\nRecovered Symbol Count:")
    print(len(recovered_symbols))

    print("\nComparison Symbol Count:")
    print(n)

    print("\nSymbol Errors:")
    print(symbol_errors)

    print("\nSymbol Error Rate:")
    print(symbol_error_rate)

    # -----------------------------------------------------

    print("\n========== RECOVERED DATA ==========")

    print("Bits  :")

    print(
        " ".join(
            f"{byte:08b}"
            for byte in recovered_data
        )
    )

    print("\nBytes :")
    print(recovered_data)

    print("\nHex   :")
    print(
        recovered_data.hex(" ")
    )

    # -----------------------------------------------------

    print("\n========== COMPARISON ==========")

    print(
        "Original Hex :",
        data.hex(" ")
    )

    print(
        "Recovered Hex:",
        recovered_data.hex(" ")
    )

    if data == recovered_data:

        print(
            "\n✅ ORIGINAL DATA == RECOVERED DATA"
        )

        print(
            "✅ VERSION 2 VERIFIED"
        )

    else:

        print(
            "\n❌ ORIGINAL DATA != RECOVERED DATA"
        )

        print(
            "❌ VERSION 2 NOT VERIFIED"
        )

    print(
        "\n===================================="
    )

    # =====================================================
    # Debug / Decision Comparison
    # =====================================================

    print("\nFirst Original Decisions:")
    print(
        np.sign(
            np.real(
                original_symbols_array[:10]
            )
        )
    )

    print("\nFirst Recovered Decisions:")
    print(
        np.sign(
            np.real(
                recovered_symbols[:10]
            )
        )
    )

    print("\nLast Original Decisions:")
    print(
        np.sign(
            np.real(
                original_symbols_array[-10:]
            )
        )
    )

    print("\nLast Recovered Decisions:")
    print(
        np.sign(
            np.real(
                recovered_symbols[-10:]
            )
        )
    )

    print("\nRRC output length:")
    print(len(rx_rrc))

    print("\nGardner input length:")
    print(len(filtered_signal))

    print("\nExpected symbols:")
    print(len(original_symbols))

    print("\nRecovered symbols:")
    print(len(recovered_symbols))

    # =====================================================
    # Gardner Debug
    # =====================================================

    print("\n========== GARDNER DEBUG ==========")

    print("\nFirst 10:")

    for d in gardner_debug[:10]:

        print(
            f"RX[{d['index']:02d}] "
            f"pointer={d['pointer']:3d} "
            f"mu={d['mu']:+.6f} "
            f"position={d['current_position']:+.6f} "
            f"error={d['error']:+.6f}"
        )

    print("\nLast 10:")

    for d in gardner_debug[-10:]:

        print(
            f"RX[{d['index']:02d}] "
            f"pointer={d['pointer']:3d} "
            f"mu={d['mu']:+.6f} "
            f"position={d['current_position']:+.6f} "
            f"error={d['error']:+.6f}"
        )


tran()
