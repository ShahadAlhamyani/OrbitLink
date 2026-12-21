# Satellite receiving telecommand / telemetry parser
# Based on CCSDS 133.0-B-2 BLUE BOOK

def space_packet(packet):

    #at least 7 & at most 65542 octets | 4.1.2.2
    if len(packet) < 7:
        print("[ERROR] PACEKT SIZE is less than expacted")
        return None
    elif len(packet) > 65542:
        print("[ERROR] PACEKT SIZE is bigger than expacted")
        return None


    # primary Header: 6 bytes | 4.1.3.1
    packet_identification = int.from_bytes(packet[0:2], "big")
    sequence_control      = int.from_bytes(packet[2:4], "big")
    packet_length_field   = int.from_bytes(packet[4:6], "big")

    # packet Identification | 4.1.3.3
    version     = (packet_identification >> 13) & 0x07
    packet_type = (packet_identification >> 12) & 0x01
    shf         = (packet_identification >> 11) & 0x01
    apid        = packet_identification & 0x07FF

    # sequence Control | 4.1.3.4
    sequence_flags = (sequence_control >> 14) & 0x03
    sequence_count = sequence_control & 0x3FFF

    # packet_length_field | 4.1.3.5
    packet_data_length  = packet_length_field + 1
    total_packet_length = 6 + packet_data_length # 6 supposed to be for data not from standard

    # Packet completeness check
    if len(packet) < total_packet_length:
        print("[ERROR] PACKET DATA LENGTH is less than it says")
        return None

    packet_data = packet[6:total_packet_length]

    check_packet_loss(apid,sequence_count)


    return {
           "version": version,
           "type": "TC" if packet_type else "TM",
           "shf": bool(shf),
           "apid": apid,
           "sequence_flags": sequence_flags,
           "sequence_count": sequence_count,
           "packet_length_field": packet_length_field,
           "packet_data_length": packet_data_length,
           "packet_data": packet_data,
           "total_packet_length":total_packet_length,
       }



last_sequence_counters = {}  # {apid: last_count}
# 4.1.3.4
def check_packet_loss(apid, sequence_count):
    if apid in last_sequence_counters:
        expected = (last_sequence_counters[apid] + 1) % 16384
        if sequence_count != expected:
            print(
                f"[WARNING] Packet Loss Detected for APID {apid}! Expected: {expected}, Got: {sequence_count}"
            )
    last_sequence_counters[apid] = sequence_count            




# frame = bytes.fromhex(
#     "02 A2 01 05 00 02 66"
#     "02 A2 01 06 00 02 66"
#     )

# space_packet(frame)