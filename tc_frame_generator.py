from fecf import crc16

def tc_frame_generator():

    #primary header
    version               = 0b00
    bypass_flag           = 0b0
    CCF                   = 0b1
    spare                 = 0b00
    Spacecraft_ID         = 0x3ff
    VCID                  = 0x3f
    # frame_length          = 0x3ff #total frame - 1
    frame_sequence_number = 0xff



    data_field = b'\xff\x00\x01'
    frame_length  = (5 + len(data_field) + 2) - 1

    primary_int = (version << 38) | (bypass_flag << 37) | (CCF << 36) | (spare << 34) | (Spacecraft_ID << 24) | (VCID << 18) | (frame_length << 8) | frame_sequence_number
    primary_bytes = primary_int.to_bytes(5, byteorder='big')


    header_and_data = primary_bytes + data_field
    calculated_crc = crc16(header_and_data)
    crc_bytes = calculated_crc.to_bytes(2, byteorder='big')

    full_frame = header_and_data + crc_bytes

    return full_frame
   