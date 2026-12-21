from transfer_frames.tm_frame import Transfer_TM


def detect_ASM(stream,clcw_callback=None):
    ASM = bytes.fromhex("1A CF FC 1D")
    cadu_len = 42  # Fixed CADU length selected for V1 simulation.
    i = 0
    frames = []

    # Loop through the stream to find all CADU frames
    while i + cadu_len <= len(stream):

        # Check if the 4 bytes of income stream match the ASM pattern
        if stream[i : i + 4] == ASM:
            print(f"[ASM] Detected | Position: {i}")

            position = i
            cadu = stream[position : position + cadu_len]
            frame = cadu[4:]  # Extract TM Frame (remove ASM)

            print(f"[CADU] Extracted | Start: {position} | End: {position + cadu_len}")
            Transfer_TM(frame,clcw_callback)

            # #debug
            # print("ASM position:", position)
            # print("CADU start:", position)
            # print("CADU end:", position + cadu_len)

            # Check if the next 4 bytes after this CADU match ASM
            next_sync = position + cadu_len # from position cause it includ ASM
            if stream[next_sync : next_sync + 4] == ASM:
                print("[ASM] Next Sync Detected")
            else:
                print("[ASM] Next Sync Not Detected")

            frames.append(frame)

            # Jump to the start of the next CADU
            i = position + cadu_len
        else:
            # Move to the next byte if ASM is not found
            i += 1

    if not frames:
        print("[ASM] Not Found")
        return None

    return frames


# stream = bytes.fromhex(
#     "AA 73 92 11"
#     "1A CF FC 1D"
#     "02 A2 01 05 00 00 "
#     "00 64 C0 07 00 03 DE AD BE EF "
#     "00 64 C0 08 00 03 11 22 33 44 "
#     "00 64 C0 09 00 03 55 66 77 88 "
#     "D9 16" #should be calculated from the transmitter not random
#     "1A CF FC 1D"
# )

# detect_ASM(stream)
