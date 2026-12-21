from integration.ground_station import GroundStation
from integration.interface import Interface
from transfer_frames.tc_frame import TC
from transfer_frames.fecf import crc16


interface = Interface()
ground = GroundStation(interface)

print("GroundStation created successfully")

frame = {
    "type": "AD",
    "N(S)": 5,
    "FDU": b"\x11\x22\x33"
}

# Encoding
encoded_frame = ground.lower.transmit_AD(frame)

# Decoding
decoded_frame = TC().unpack(encoded_frame)

# Results
print("Output Type:", type(encoded_frame))
print("Total Length:", len(encoded_frame))
print("Decoded Frame:", decoded_frame)

# FECF Verification
print("FECF Match:",
      crc16(encoded_frame[:-2]) ==
      int.from_bytes(encoded_frame[-2:], "big"))