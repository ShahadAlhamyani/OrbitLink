from ASM import detect_ASM


def cadu(stream):


    frame = detect_ASM(stream)

    if frame is None:
        return


stream = bytes.fromhex(
    # --- NOISE BEFORE CADU ---
    "AA 73 92 11 "
    # =========================================================================
    # CADU 1 (42 Bytes: 4B ASM + 38B Frame)
    # Packet 3 (APID 400): 10 Bytes sent in Frame 1 (Header + 4B Data)
    # =========================================================================
    "1A CF FC 1D "  # ASM 1
    "02 A2 01 05 00 00 "  # Header 1 (FHP = 0)
    "00 64 C0 06 00 03 DE AD BE EF "  # Packet 1 (APID 100)
    "00 64 C0 08 00 03 11 22 33 44 "  # Packet 2 (APID 100)
    "01 90 C0 07 00 05 11 22 33 44 "  # Packet 3 Part 1 (APID 400 - 10 Bytes)
    "68 76 "  # Correct CRC for Frame 1
    # =========================================================================
    # CADU 2 (42 Bytes: 4B ASM + 38B Frame)
    # FHP = 2 -> First 2 Bytes (55 66) complete APID 400.
    # Packet 4 (APID 100) starts immediately at index 2.
    # =========================================================================
    "1A CF FC 1D "  # ASM 2
    "02 A2 01 06 00 02 "  # Header 2 (FHP = 2)
    "55 66 "  # Packet 3 Part 2 (APID 400 - Remaining 2 Bytes)
    "00 64 C0 09 00 03 55 66 77 88 "  # Packet 4 (APID 100)
    "07 FF C0 0A 00 0B AA AA AA AA AA AA AA AA AA AA AA AA "  # Idle Packet (APID 2047)
    "77 62 "  # Correct CRC for Frame 2
    "1A CF FC 1D "  # ASM 3
)

cadu(stream)