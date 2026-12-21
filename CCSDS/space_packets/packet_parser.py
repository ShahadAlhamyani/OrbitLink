from pathlib import Path

CONFIG_DIR = Path(__file__).resolve().parents[1] / "config"

import json 


with open(CONFIG_DIR / "mission_apids.json", "r") as file:
    apid_map = json.load(file)



def parse_space_packet(packet):


    # check header | and if the packet is less it means 
    # it is a rest of previous packet and will be saved in buffer
    if len(packet) < 6:
        return None

    # primary Header: 6 bytes
    packet_identification = int.from_bytes(packet[0:2], "big")
    sequence_control      = int.from_bytes(packet[2:4], "big")
    packet_length_field   = int.from_bytes(packet[4:6], "big")


    # CCSDS definition: packet_length_field = (packet_data_length - 1)
    # so we add 1 to get the actual data length
    packet_data_length  = packet_length_field + 1
    total_packet_length = 6 + packet_data_length

    if len(packet) < total_packet_length:
        return None

    packet_data = packet[6:total_packet_length]

    # packet Identification
    version     = (packet_identification >> 13) & 0x07
    packet_type = (packet_identification >> 12) & 0x01
    shf         = (packet_identification >> 11) & 0x01
    apid        = packet_identification & 0x07FF
    # print(f"type is {type(apid)}")
         


    # sequence Control
    sequence_flags = (sequence_control >> 14) & 0x03
    sequence_count = sequence_control & 0x3FFF

    check_packet_loss(apid,sequence_count)

    if apid ==  2047:
            print("IDLE PACKET (Padding)")
            return {
                "apid": 2047,
                "total_packet_length": total_packet_length,
                "is_idle": True,
            } 

    # packet Data Field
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
                scale = definition.get("scale", 1.0)
                final_value = int.from_bytes(raw, "big")
                value = final_value * scale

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
    # print(f"packet_data is            : {packet_data}")  
    print("packet_data is            :", packet_data.hex(" ").upper())  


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
        "is_idle": False,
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
# # )

# # parse_space_packet(frame)
# packet_A = bytes.fromhex(
#     "00 64 C0 07 00 03 DE AD BE EF"
# )

# packet_B = bytes.fromhex(
#     "00 64 C0 08 00 03 11 22 33 44"
# )

# packet_C = bytes.fromhex(
#     "00 64 C0 09 00 03 AA BB CC DD"
# )

# part_B_1 = packet_B[:5]
# part_B_2 = packet_B[5:]

# frame1 = packet_A + part_B_1
# frame2 = part_B_2 + packet_C

# print("\n========== FRAME 1 ==========")
# parse_space_packet(frame1)

# print("BUFFER:", packet_buffer.hex())

# print("\n========== FRAME 2 ==========")
# parse_space_packet(frame2)

# print("BUFFER:", packet_buffer.hex())