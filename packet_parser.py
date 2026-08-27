import json 


with open("mission_apids.json", "r") as file:
    apid_map = json.load(file)


def parse_space_packet(packet):
   

    if len(packet) < 6:
        return None

    # Primary Header: 6 bytes
    packet_identification = int.from_bytes(packet[0:2], "big")
    sequence_control      = int.from_bytes(packet[2:4], "big")
    packet_length_field   = int.from_bytes(packet[4:6], "big")


    # Packet Identification
    version     = (packet_identification >> 13) & 0x07
    packet_type = (packet_identification >> 12) & 0x01
    shf         = (packet_identification >> 11) & 0x01
    apid        = packet_identification & 0x07FF
    # print(f"type is {type(apid)}")


    # Sequence Control
    sequence_flags = (sequence_control >> 14) & 0x03
    sequence_count = sequence_control & 0x3FFF

    check_packet_loss(apid,sequence_count)

    # CCSDS Packet Length
    packet_data_length = packet_length_field + 1


    # Check that complete packet exists
    total_packet_length = 6 + packet_data_length

    if len(packet) < total_packet_length:
        return None

    # Packet Data Field
    packet_data = packet[6:total_packet_length]

    apid_info = apid_map.get(str(apid))

    if apid_info is None:
        print(f"Unknown APID: {apid}")
    else:
        print("APID NAME is              :", apid_info["name"])
        print("APID TYPE is              :", apid_info["type"])
        fields = apid_info["fields"]

        for name, definition in fields.items():

            offset = definition["offset"]
            length = definition["length"]
            data_type = definition["type"]
            unit = definition["unit"]

            raw = packet_data[offset:offset + length]

            if data_type == "uint8":
                value = int.from_bytes(raw, "big")

            elif data_type == "uint16":
                value = int.from_bytes(raw, "big")

            elif data_type == "int8":
                value = int.from_bytes(raw, "big", signed=True)    
                
            print(name, "=", value, unit)
            # print(f"value type is {type(value)}")
            # print(f"length type is {type(length)}")



  
    print(f"version of data packet is : {version}")
    print(f"type is                   : {'TC' if packet_type else 'TM'}")
    print(f"shf is                    : {shf}")
    print(f"apid is                   : {apid}")
    print(f"sequence_flags is         : {sequence_flags}")
    print(f"sequence_count is         : {sequence_count}")
    print(f"packet_length_field is    : {packet_length_field}")
    print(f"packet_data_length is     : {packet_data_length}")
    print(f"packet_data is            : {packet_data}")    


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
    }


last_sequence_counters = {}  # {apid: last_count}

def check_packet_loss(apid, sequence_count):
    if apid in last_sequence_counters:
        expected = (last_sequence_counters[apid] + 1) % 16384
        if sequence_count != expected:
            print(
                f"[WARNING] Packet Loss Detected for APID {apid}! Expected: {expected}, Got: {sequence_count}"
            )
    last_sequence_counters[apid] = sequence_count


# frame = bytes.fromhex(
#        "00 64 C0 07 00 03 DE AD BE EF "
# )

# parse_space_packet(frame)