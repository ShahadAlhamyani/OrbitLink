from transfer_frames.tm_frame import pack_tm_header
from transfer_frames.fecf import crc16


def tm_frame_generator(
    data_field,
    clcw,
    Spacecraft_ID,
    VCID,
    Master_Channel_Count,
    Virtual_Channel_Count,
    first_header_pointer
):

    # Primary Header
    primary_header = pack_tm_header(
        version=0,
        Spacecraft_ID=Spacecraft_ID,
        VCID=VCID,
        OCF_flag=1,
        Master_Channel_Count=Master_Channel_Count,
        Virtual_Channel_Count=Virtual_Channel_Count,
        secondary_flag_header=0,
        synchronization_flag=0,
        packet_order_flag=0,
        segment_length_ID=0b11,
        first_header_pointer=first_header_pointer
    )

    # OCF
    ocf = clcw.to_bytes(4, "big")

    # TM Frame without FECF
    frame_data = primary_header + data_field + ocf

    # FECF
    calculated_crc = crc16(frame_data)
    fecf = calculated_crc.to_bytes(2, "big")

    # Complete TM Transfer Frame
    tm_frame = frame_data + fecf

    # ASM
    asm = bytes.fromhex("1A CF FC 1D")

    # Complete CADU
    cadu = asm + tm_frame

    return cadu