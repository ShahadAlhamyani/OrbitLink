from Transfer_frame import Transfer


def detect_ASM(stream):

    ASM = bytes.fromhex("1A CF FC 1D")

    i=0
    position = None

    while i+4 <= len(stream):
        if stream[i:i+4] == ASM:
            print("===============================")
            print("         ASM FOUND              ")
            print("===============================")
            position = i
            break
        i+=1

    if position is None:
        print("ASM NOT FOUND")
        return None


    # it should not be fixd 42 it should be determaind from APID 
    # where it reads packet length

    cadu = stream[position:position+42]    
    frame = cadu[4:]
    print("       Frame was send      ")
    transfer = Transfer(frame)
    print("ASM position:", position)
    print("CADU start:", position)
    print("CADU end:", position + 42)


    

    syn_check = position+len(cadu)

    if stream[syn_check:syn_check+4] == ASM:
        print("synchronized SYNC LOCKED")
    else:
        print("no synchronization")    

    return {"frame":frame}       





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
