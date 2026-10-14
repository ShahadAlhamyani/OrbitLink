from tm_frame import Transfer_TM


def detect_ASM(stream):
    ASM = bytes.fromhex("1A CF FC 1D")
    cadu_len = 42 #based on ccsds cadu length should be fixed
    i = 0
    frames = []

    # Loop through the stream to find all CADU frames
    while i + cadu_len <= len(stream):

        # Check if the 4 bytes of income stream match the ASM pattern
        if stream[i : i + 4] == ASM:
            print("===============================")
            print("         ASM FOUND             ")
            print("===============================")

            position = i
            cadu = stream[position : position + cadu_len]
            frame = cadu[4:]  # Extract TM Frame (remove ASM)

            print("       Frame was sent      ")
            Transfer_TM(frame)

            #debug
            print("ASM position:", position)
            print("CADU start:", position)
            print("CADU end:", position + cadu_len)

            # Check if the next 4 bytes after this CADU match ASM
            next_sync = position + cadu_len # from position cause it includ ASM
            if stream[next_sync : next_sync + 4] == ASM:
                print("synchronized SYNC LOCKED")
            else:
                print("no synchronization")

            frames.append(frame)

            # Jump to the start of the next CADU
            i = position + cadu_len
        else:
            # Move to the next byte if ASM is not found
            i += 1

    if not frames:
        print("ASM NOT FOUND")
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
