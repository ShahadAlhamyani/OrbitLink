from packet_parser import parse_space_packet
from crc import crc16



def Transfer(frame):

    #TM
    Primary_header = int.from_bytes(frame[0:6], "big")
    data_field = frame[6:-2]
    #OCF | operational control field optional
    CRC = frame[-2:]

# ################

#     offset = 0
#     counter = 1

#     for i in range(3): 

#         packet = data_field[offset:]#from the start

#         if len(packet) < 6:
#             print("Invalid Space Packet Header")
#             break

#         packet_header = int.from_bytes(packet[0:6], "big")

#         packet_length = packet_header & 0xFFFF
#         total_length = packet_length + 7

#         print("===============================")
#         print(f"       SPACE PACKET #{counter}")
#         print("===============================")
#         counter += 1

#         if len(packet) < total_length:
#             print("Incomplete Space Packet")
#             break

#         space_packet = packet[:total_length]

#         print(f"Packet {i + 1}: {space_packet.hex()}")

#         offset += total_length
#         result = parse_space_packet(space_packet)
# ##########################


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


    # data_status split it
    secondary_flag_header = (data_status >> 15) & 0b1
    synchronization_flag  = (data_status >> 14) & 0b1 
    packet_order_flag     = (data_status >> 13) & 0b1
    segment_length_ID     = (data_status >> 11) & 0b11
    first_header_pointer  = data_status & 0x7FF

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

    
    # data_field #
    # the < is special way of CCSDS for FHP and there are other cases  like =
    
    # position = first_header_pointer
    # counter = 1
    # while position < len(data_field):
        
    #     print("===============================")
    #     print(f"       SPACE PACKET #{counter}")
    #     print("===============================")
    #     # counter += 1
    #     space_packet = data_field[position:]
    #     result = parse_space_packet(space_packet)

    #     if result is None:
    #         break

    #     packet_total_length = 6 + result["packet_data_length"]
    #     position += packet_total_length
    #     counter += 1


################

    offset = 0
    counter = 1

    for i in range(3): 

        packet = data_field[offset:]#from the start

        if len(packet) < 6:
            print("Invalid Space Packet Header")
            break

        packet_header = int.from_bytes(packet[0:6], "big")

        packet_length = packet_header & 0xFFFF
        total_length = packet_length + 7

        print("===============================")
        print(f"       SPACE PACKET #{counter}")
        print("===============================")
        counter += 1

        if len(packet) < total_length:
            print("Incomplete Space Packet")
            break

        space_packet = packet[:total_length]

        print(f"Packet {i + 1}: {space_packet.hex()}")

        offset += total_length
        result = parse_space_packet(space_packet)
##########################


    validate_frame(frame)

    return{
        "first_header_pointer":first_header_pointer,
        "data_field": data_field,
    }


## i think here it should handel packet buffer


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