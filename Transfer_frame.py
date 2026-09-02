from packet_parser import parse_space_packet
from crc import crc16

packet_buffer = b""

def Transfer(frame):

    global packet_buffer

    #TM
    Primary_header = int.from_bytes(frame[0:6], "big")
    data_field = frame[6:-2]
    #OCF | operational control field optional
    CRC = frame[-2:]


    # Primary_header #
    version               = (Primary_header >> 46) & 0b11
    Spacecraft_ID         = (Primary_header >> 36) & 0x3FF
    VCID                  = (Primary_header >> 33) & 0b111
    OCF_falg              = (Primary_header >> 32) & 0b1
    Master_Channel_Count  = frame[2]
    Virtual_Channel_Count = frame[3]
    data_status           = int.from_bytes(frame[4:6], "big")

    #handling VCID
    channel = virtual_channel(VCID)


    # data_status 
    secondary_flag_header = (data_status >> 15) & 0b1
    synchronization_flag  = (data_status >> 14) & 0b1 
    packet_order_flag     = (data_status >> 13) & 0b1
    segment_length_ID     = (data_status >> 11) & 0b11
    first_header_pointer  = data_status & 0x7FF


    # print ---------------

    print("===============================")
    print("         TM FRAME              ")
    print("===============================")
    print(f"version of frame is       : {version               }")
    print(f"Spacecraft_ID is          : {Spacecraft_ID         }")
    print(f"VCID is                   : {channel               }")
    print(f"OCF_falg is               : {OCF_falg              }")
    print(f"Master_Channel_Count is   : {Master_Channel_Count  }")
    print(f"Virtual_Channel_Count is  : {Virtual_Channel_Count }")

    #data status
    print(f"secondary_flag_header is  :{secondary_flag_header}")
    print(f"synchronization_flag is   :{synchronization_flag }")
    print(f"packet_order_flag is      :{packet_order_flag    }")
    print(f"segment_length_ID is      :{segment_length_ID    }")
    print(f"first_header_pointer is   :{first_header_pointer }")


    # validate frame---------------
    
    if not validate_frame(frame):
        print("[ERROR] Frame is corrupted! Frame dropped and buffer cleared.")
        packet_buffer = b""  
        return {
            "first_header_pointer": first_header_pointer,
            "data_field": data_field,
            "valid": False
        }


    # buffer logic ------------


    # FHP is only used to locate the FIRST packet | it does NOT determine packet length
    offset = first_header_pointer

    if packet_buffer:

        # This means that the entire frame does not contain the beginning of any new packet
        # all its contents are simply a continuation and completion of the previous packet 
        # (and it will continue in the buffer awaiting the next frame

        # offset here point to FHP and it means that this frame contains no new packet
        if offset == 2047: # based on ccsds 2047 means this frame is a completion of the previous packet
            packet_buffer += data_field 
            print("whole frame added to buffer for ongoing packet")
            return {
                "first_header_pointer": first_header_pointer,
                "data_field": data_field,
                "valid": True
            }
        else: # This means that the first 10 bytes (bytes 0 to 9) are the continuation 
              # and end of the previous packet stored in the buffer. 
              # Byte 10 is the beginning of the first new packet within this frame.
            completed_packet = packet_buffer + data_field[:offset]
            print("Reassembled split packet using buffer and FHP offset.")
            parse_space_packet(completed_packet)
            packet_buffer = b""
            

    packet_number = 1
    while offset < len(data_field):
        current_data = data_field[offset:]

        if len(current_data) < 6 :
            packet_buffer = current_data
            print(f"Remaining bytes ({len(current_data)}) too short for header -> Saved to Buffer.")
            break

        print("===============================")
        print(f"       SPACE PACKET {packet_number}")
        print("===============================")

        result = parse_space_packet(current_data)


        # if the packet is less than required it is a rest of previous one so save it to buffer
        if result is None:
            packet_buffer = current_data
            print("Incomplete Space Packet -> Saved remaining bytes to Buffer.")
            break

        # if the APID = 2047 then it's idle packet therefore don't save it into buffer
        if result.get("is_idle"):
            print("Skipping Idle Packet padding bytes..")
            offset += result["total_packet_length"]
            packet_buffer = b""
            continue

        offset += result["total_packet_length"]
        packet_number += 1

    return {
        "first_header_pointer": first_header_pointer,
        "data_field": data_field,
        "valid": True
    }



def validate_frame(frame):

    data = frame[:-2]
    frame_fecf = frame[-2:]
    received_fecf = int.from_bytes(frame_fecf, "big")
    calculated_fecf = crc16(data)

    print("===============================")
    if calculated_fecf == received_fecf:    
        print("         VALID       ")
    else:
        print("         INVALID     ")
    print("===============================")    
    print(f"Calculated FECF: 0x{calculated_fecf:04X}")
    print(f"Received FECF:   0x{received_fecf:04X}")
    return calculated_fecf == received_fecf


def virtual_channel(vcid):
    if vcid == 0:
       return "Virtual Channel is for HOUSEKEEPING"
    elif vcid == 1:
       return "Virtual Channel is for PAYLOAD"
    elif vcid == 2:
       return "Virtual Channel is for ATTITUDE"
    else:
       return "unused channel"



##main##

# frame = bytes.fromhex(
#     "02 A2 01 05 00 00 "
#     "00 64 C0 07 00 03 DE AD BE EF "
#     "00 64 C0 08 00 03 11 22 33 44 "
#     "00 64 C0 09 00 03 55 66 77 88 "
#     "D5 65" #should be calculated from the transmitter not random
# )
# #     "02 A2 01 05 00 02 "
# #     "00 64 C0 07 00 03 DE AD BE EF "
# #     "12 34"

# Transfer(frame)