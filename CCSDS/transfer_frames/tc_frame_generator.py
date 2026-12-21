from transfer_frames.fecf import crc16
from transfer_frames.tc_frame import TC


def tc_frame_generator(bypass_flag, CCF, frame_sequence_number,
                       data_field, Spacecraft_ID, VCID):

    # Frame Length
    frame_length = (5 + len(data_field) + 2) - 1

    # Create TC Header Object
    tc = TC(
        version=0,
        bypass_flag=bypass_flag,
        control_flag=CCF,
        Reserved=0,
        Spacecraft_ID=Spacecraft_ID,
        VCID=VCID,
        frame_length=frame_length,
        frame_sequence_number=frame_sequence_number
    )

    # Primary Header Encoding
    primary_int = tc.pack()
    primary_bytes = primary_int.to_bytes(5, byteorder="big")

    # FECF Calculation
    header_and_data = primary_bytes + data_field
    calculated_crc = crc16(header_and_data)
    crc_bytes = calculated_crc.to_bytes(2, byteorder="big")

    # TC Transfer Frame Assembly
    full_frame = header_and_data + crc_bytes

    return full_frame