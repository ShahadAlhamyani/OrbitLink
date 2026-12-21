from pathlib import Path

CONFIG_DIR = Path(__file__).resolve().parents[1] / "config"

import json 

# Based on CCSDS 133.0-B-2 BLUE BOOK

with open(CONFIG_DIR / "mission_apids.json", "r") as file:
    apid_map = json.load(file)


def telemetry_handler(packet):

    apid = packet["apid"] 
    packet_data = packet["packet_data"] 
    

    apid_info = apid_map.get(str(apid))


    if apid_info is None:
        print(f"[Telemetry] Unknown APID | {apid}")
    else:
        print(f"==== [Telemetry] {apid_info['name']} Received ====")
        print(f"    [APID] : {apid}")
        print(f"    [Type] : {apid_info['type']}")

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

            print(f"    {f'[{name}]':<23}: {value} {unit}")    
            # print(name, "=", value, unit)
            # print(f"value type is {type(value)}")
            # print(f"length type is {type(length)}")
