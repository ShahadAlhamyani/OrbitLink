# from packet_parser import parse_space_packet
from space_packets.space_packet import space_packet
from space_packets.telemetry_handler import telemetry_handler
from transfer_frames.fecf import crc16

# Based on CCSDS 132.0-B-3 BLUE BOOK 
# TM station downlink

# for all the buffers | 4.3.2.1
packet_buffers = {} #Transfer Frame / FHP

# Buffers for Application Layer Packet Segmentation (CCSDS 133.0-B-2)
segment_buffers = {} #Packet Segmentation

frame_counter = 0

def Transfer_TM(frame,clcw_callback=None):

    global frame_counter
    frame_counter += 1

    #TM | 4.1.1.1
    Primary_header = int.from_bytes(frame[0:6], "big")
    CRC = frame[-2:] # optional 


    # Primary_header | 4.1.2.1
    # version and Spacecraft_ID are known as Master Channel Identifier
    version               = (Primary_header >> 46) & 0b11
    Spacecraft_ID         = (Primary_header >> 36) & 0x3FF
    VCID                  = (Primary_header >> 33) & 0b111
    OCF_falg              = (Primary_header >> 32) & 0b1
    Master_Channel_Count  = frame[2]
    Virtual_Channel_Count = frame[3]
    data_status           = int.from_bytes(frame[4:6], "big")

    # 4.3.4.3
    check_vc_frame_loss(VCID, Virtual_Channel_Count)

    # Handling OCF & Data Field | 4.1.5
    if OCF_falg:
        OCF = frame[-6:-2]
        data_field = frame[6:-6]
        CLCW = int.from_bytes(OCF, "big")
        
    else:
        data_field = frame[6:-2]  


    # Handling VCID
    channel = virtual_channel(VCID)


    # Fetch VCID-specific buffer | 4.3.2.1
    current_buffer = packet_buffers.get(VCID, b"")

    # data_status | 4.1.2.7.2
    secondary_flag_header = (data_status >> 15) & 0b1
    synchronization_flag  = (data_status >> 14) & 0b1 
    packet_order_flag     = (data_status >> 13) & 0b1
    segment_length_ID     = (data_status >> 11) & 0b11
    first_header_pointer  = data_status & 0x7FF
   

    if secondary_flag_header == 1:
        print(f"[WARNING] VCID {VCID}: Secondary Header detected but not supported in this system!")

    # print ---------------
    print("===============================")
    print(f"         TM FRAME {frame_counter}")
    print("===============================")
    # print(f"version of frame is       : {version               }")
    print(f"[Spacecraft_ID]           : {Spacecraft_ID         }")
    print(f"[VCID]                    : {channel               }")
    print(f"[OCF_falg]                : {OCF_falg              }")
    print(f"[Master_Channel_Count]    : {Master_Channel_Count  }")
    print(f"[Virtual_Channel_Count]   : {Virtual_Channel_Count }")
    print(f"[secondary_flag_header]   :{secondary_flag_header}")
    print(f"[synchronization_flag]    :{synchronization_flag }")
    print(f"[packet_order_flag]       :{packet_order_flag    }")
    print(f"[segment_length_ID]       :{segment_length_ID    }")
    print(f"[first_header_pointer]    :{first_header_pointer }")



    # validate frame CRC | 4.1.6
    if not validate_frame(frame):
        print("[ERROR] Frame is corrupted! Frame dropped and buffer cleared.")
        packet_buffers[VCID] = b"" 
        return None

    # CLCW Delivery
    if OCF_falg and clcw_callback is not None:
        clcw_callback(CLCW)


    # FHP is only used to locate the FIRST packet | it does NOT determine packet length
    offset = first_header_pointer # 4.1.2.7.6.3

    # CASE 1 | Link Layer
    # Handle Idle Frame (OID) | 4.1.2.7.6.5
    if offset == 2046:
        print(f"[INFO] VCID {VCID}: Idle Frame (OID) received. Ignoring.")
        return None


    # CASE 2 | Link Layer
    # Handle Continuation Frame (FHP == 2047) | 4.1.2.7.6.4
    if offset == 2047:
        if current_buffer:
            packet_buffers[VCID] = current_buffer + data_field
            print(f"VCID {VCID}: Whole frame added to buffer for ongoing packet.")
        else:
            print(f"[WARNING] VCID {VCID}: FHP is 2047 but no prior buffer exists! Ignoring frame contents.")
        return None    
        

    # CASE 3 | Link / App Layer |4.1.4.5
    # FHP > 0 + Buffer exists
    # Complete the packet from the previous frame
    if offset > 0 and current_buffer:

        completed_packet = (
            current_buffer +
            data_field[:offset]
        )

        result = space_packet(completed_packet)

        if result is None:

            # Packet is still incomplete
            packet_buffers[VCID] = completed_packet

            print(
                f"VCID {VCID}: "
                "Previous packet is still incomplete. "
                "Buffer preserved."
            )

            return

        # Previous packet is complete
        packet_buffers[VCID] = b""
        telemetry_handler(result)



    # CASE 4 | Link Layer | 4.3.2.4
    # FHP = 0 + Buffer exists
    # Current frame starts a new packet.
    # Old buffer cannot be continued by this frame.

    elif offset == 0 and current_buffer:

        print(
            f"[WARNING] VCID {VCID}: "
            "FHP=0 but an old incomplete packet exists. "
            "Old buffer discarded."
        )

        packet_buffers[VCID] = b""
        current_buffer = b"" 

    # CASE 5 | Link Layer | 4.1.2.7.6.3
    # FHP > 0 + No Buffer
    # There is no previous packet to complete.
    # Start parsing from FHP
    elif offset > 0 and not current_buffer:

        print(
            f"[WARNING] VCID {VCID}: "
            f"FHP={offset} but no previous packet exists. "
            f"Skipping first {offset} bytes."
        )     
        

    # CASE 6 | App Layer + CASE 7 | Link Layer
    # (Default Normal Flow) | Parse new Space Packets
    # FHP = 0 + No Buffer: Standard clean frame | 4.1.2.7.6.1
    packet_number = 1
    while offset < len(data_field):
        current_data = data_field[offset:]

        if len(current_data) < 6:
            current_buffer = current_data
            print(f"VCID {VCID}: Remaining bytes ({len(current_data)}) saved to Buffer.")
            break

        result = space_packet(current_data)

        if result is None:
            current_buffer = current_data
            print(f"VCID {VCID}: Incomplete Space Packet -> Saved remaining bytes to Buffer.")
            break

        # Process application layer packet & segmentation flags
        process_space_packet(VCID, result)

        offset += result["total_packet_length"]
        packet_number += 1

    packet_buffers[VCID] = current_buffer


def process_space_packet(vcid, result):
    """ Handles Idle Packets, Segmentation Flags, and Hand-off to Telemetry Handler """
    apid = result["apid"]

    # CASE 7 | CCSDS 133.0-B-2 | 4.1.3.3.4.4 (IDLE Packet Check)
    if apid == 2047:
        print(f"[SpacePacket] Idle Packet Skipped | APID: 2047")
        return
    
    if apid == 0 and result["sequence_flags"] == 0b00 and not any(result["packet_data"]):
        # Ignore trailing zeros at the end of the frame.
        return
    
    # CASE 6 | CCSDS 133.0-B-2 | 4.1.3.4.2 (Sequence Flags Check)
    seq_flags = result["sequence_flags"]
    # seg_buffer = segment_buffers.get(apid, b"")
    segment_key = (vcid, apid)
    seg_buffer = segment_buffers.get(segment_key, b"")

    if seq_flags == 0b11:  # Unsegmented
        telemetry_handler(result)

    elif seq_flags == 0b01:  # First Segment
        # segment_buffers[apid] = result["packet_data"]
        segment_buffers[segment_key] = result["packet_data"]
        print(f"VCID {vcid}: First Segment of Packet received (APID {apid}). Saved to segment buffer.")

    elif seq_flags == 0b00:  # Continuation Segment
        if seg_buffer:
            # segment_buffers[apid] = seg_buffer + result["packet_data"]
            segment_buffers[segment_key] = (seg_buffer + result["packet_data"])
            print(f"VCID {vcid}: Continuation Segment appended to segment buffer (APID {apid}).")
        else:
            print(f"[WARNING] VCID {vcid}: Continuation Segment received without First Segment for APID {apid}!")

    elif seq_flags == 0b10:  # Last Segment
        if seg_buffer:
            result["packet_data"] = seg_buffer + result["packet_data"]
            telemetry_handler(result)
            segment_buffers[apid] = b""
            print(f"VCID {vcid}: Last Segment received. Packet APID {apid} completely reassembled.")
        else:
            print(f"[WARNING] VCID {vcid}: Last Segment received without active segment buffer for APID {apid}!")

# need test
def pack_tm_header(
    version,
    Spacecraft_ID,
    VCID,
    OCF_flag,
    Master_Channel_Count,
    Virtual_Channel_Count,
    secondary_flag_header,
    synchronization_flag,
    packet_order_flag,
    segment_length_ID,
    first_header_pointer
):

    Primary_header = 0

    Primary_header |= (version & 0b11) << 46
    Primary_header |= (Spacecraft_ID & 0x3FF) << 36
    Primary_header |= (VCID & 0b111) << 33
    Primary_header |= (OCF_flag & 0b1) << 32

    Primary_header |= (Master_Channel_Count & 0xFF) << 24
    Primary_header |= (Virtual_Channel_Count & 0xFF) << 16

    Primary_header |= (secondary_flag_header & 0b1) << 15
    Primary_header |= (synchronization_flag & 0b1) << 14
    Primary_header |= (packet_order_flag & 0b1) << 13
    Primary_header |= (segment_length_ID & 0b11) << 11
    Primary_header |= first_header_pointer & 0x7FF

    return Primary_header.to_bytes(6, "big")


def validate_frame(frame):

    data = frame[:-2]
    frame_fecf = frame[-2:]
    received_fecf = int.from_bytes(frame_fecf, "big")
    calculated_fecf = crc16(data)

    if calculated_fecf == received_fecf:    
        print("[FECF] Validation Passed")
    else:
        print("[FECF] Validation Failed")
    print("===============================")    
    print(f"[Calculated] : 0x{calculated_fecf:04X}")
    print(f"[Received]   :   0x{received_fecf:04X}")
    return calculated_fecf == received_fecf # temp
    # return True



def virtual_channel(vcid):
    if vcid == 0:
       return "Virtual Channel is for HOUSEKEEPING"
    elif vcid == 1:
       return "Virtual Channel is for PAYLOAD"
    elif vcid == 2:
       return "Virtual Channel is for ATTITUDE"
    else:
       return "unused channel"
last_vc_counters = {}  # {vcid: last_count}


def check_vc_frame_loss(vcid, vc_count):
    if vcid in last_vc_counters:
        expected = (last_vc_counters[vcid] + 1) % 256
        if vc_count != expected:
            print(f"[WARNING] VCID {vcid} Frame Loss! Expected {expected}, got {vc_count}. Clearing Buffer.")
            packet_buffers[vcid] = b""  # Immediately flush the buffer to prevent merging broken packets.
    last_vc_counters[vcid] = vc_count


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