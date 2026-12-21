from synchronization.ASM import detect_ASM


def cadu(stream,clcw_callback=None):


    frame = detect_ASM(stream,clcw_callback)

    if frame is None:
        return


# stream = bytes.fromhex(
#     # --- NOISE BEFORE CADU ---
#     "AA 73 92 11 "
#     # =========================================================================
#     # CADU 1 (42 Bytes: 4B ASM + 38B Frame)
#     # Packet 3 (APID 400): 10 Bytes sent in Frame 1 (Header + 4B Data)
#     # =========================================================================
#     "1A CF FC 1D "  # ASM 1
#     "02 A0 01 FF 00 00 "  # Header 1 (FHP = 0)
#     "00 64 C0 06 00 03 DE AD BE EF "  # Packet 1 (APID 100)
#     "00 64 C0 08 00 03 11 22 33 44 "  # Packet 2 (APID 100)
#     "01 90 C0 07 00 05 11 22 33 44 "  # Packet 3 Part 1 (APID 400 - 10 Bytes)
#     " C3BA"  # Correct CRC for Frame 1
#     # =========================================================================
#     # CADU 1 (42 Bytes: 4B ASM + 38B Frame)
#     # Packet 3 (APID 400): 10 Bytes sent in Frame 1 (Header + 4B Data)
#     # =========================================================================
#     "1A CF FC 1D "  # ASM 1
#     "02 A0 01 00 00 02 "  # Header 1 (FHP = 0)
#     "BE EF "  # Packet 1 (APID 100)
#     "00 90 C0 08 00 03 11 22 33 44 "  # Packet 2 (APID 100)
#     "00 64 C0 08 00 03 11 22 33 44 "  # Packet 3 (APID 100)
#     "9C5D"  # Correct CRC for Frame 1
# )

