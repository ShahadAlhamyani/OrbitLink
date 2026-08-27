from ASM import detect_ASM


def cadu(stream):


    frame = detect_ASM(stream)

    if frame is None:
        return

stream = bytes.fromhex(
    "AA 73 92 11"
    "1A CF FC 1D"
    "02 A2 01 05 00 00 "
    "00 64 C0 06 00 03 DE AD BE EF "
    "00 64 C0 08 00 03 11 22 33 44 "
    # "01 2C C0 07 00 01 11 22 "
    "00 64 C0 09 00 03 55 66 77 88 "
    "D9 16"#should be calculated from the transmitter not random
    "1A CF FC 1D"
)

cadu(stream)