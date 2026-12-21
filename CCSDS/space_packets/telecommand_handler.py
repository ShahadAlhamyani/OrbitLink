from pathlib import Path

CONFIG_DIR = Path(__file__).resolve().parents[1] / "config"

import json

with open(CONFIG_DIR / "commands.json", "r") as file:
    COMMANDS = json.load(file)


def telecommand_handler(packet): 

    if packet is None:
        return None

    if packet["type"] != "TC":
        return None

    apid = packet["apid"]
    packet_data = packet["packet_data"]

    print("\n==== [Telecommand] Command Received ====")
    print(f"    [APID]           : {apid}")
    print(f"    [Sequence Count] : {packet['sequence_count']}")
    print(f"    [Packet Data]    : {packet_data.hex()}")

    packet_data = packet["packet_data"]

    if len(packet_data) < 1:
        return None

    command_id = packet_data[0]

    print(f"    [Command ID]           : {command_id}\n")

    command = COMMANDS.get(str(command_id))

    if command is None:
        return None

    return {
        "apid": packet["apid"],
        "command_id": command_id,
        "command": command["name"],
        "arguments": packet_data[1:]
    }
