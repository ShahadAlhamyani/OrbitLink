import json
from fecf import crc16
from tc_frame import TC


# هذه الدالة حاليًا هي فعليًا TC frame classifier أكثر من كونها Command Handler.
with open("commands.json", "r") as file:
    COMMANDS = json.load(file)

frame = TC()

Spacecraft_ID = "Shahad"

def command_handler(frame):


    # 4.1.4.2.2 
    if not validate_tc_frame(frame):
        print("[Error: TC Frame CRC corrupt, Frame ignored")
        return

    # 4.1.2.5.2
    if frame.Spacecraft_ID != "Shahad":
        return

    

    # 4.1.2.3.3
    if  frame.bypass_flag == 0  and frame.CCF == 0:
        # farm(command) it will compare ns with vr 
        return "Type-AD"
    elif frame.bypass_flag == 0  and frame.CCF == 1:
        return "Reserved for future application." 
    elif frame.bypass_flag == 1  and frame.CCF == 0: 
        # farm(command) it will pass farm to be exacuted 
        return "Type-BD"
    elif frame.bypass_flag == 1  and frame.CCF == 1: 
        # farm(command) it will unlock farm and update vr manually
        return "Type-BC"      


def packet(packet): 

    if packet is None:
        return None

    if packet["type"] != "TC":
        return None

    apid = packet["apid"]
    packet_data = packet["packet_data"]

    print("----- Telecommand -----")
    print("APID            :", apid)
    print("Sequence Count  :", packet["sequence_count"])
    print("Packet Data     :", packet_data.hex())

    packet_data = packet["packet_data"]

    if len(packet_data) < 1:
        return None

    command_id = packet_data[0]

    print("Command ID      :", command_id)

    command = COMMANDS.get(str(command_id))

    if command is None:
        return None

    return {
        "apid": packet["apid"],
        "command_id": command_id,
        "command": command["name"],
        "arguments": packet_data[1:]
    }

# def Type_AD(command):
#     farm(command)

def validate_tc_frame(frame):
    # Standard TC CRC validation logic
    data = frame[:-2]
    received_crc = int.from_bytes(frame[-2:], "big")
    return crc16(data) == received_crc