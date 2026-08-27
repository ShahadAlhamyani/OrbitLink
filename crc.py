      
def crc16(data):

    crc = 0xFFFF
    polynomial = 0x1021

    for byte in data:

        # shift byte to MSB, casue it's 16 bit     
        crc ^= byte << 8

        for _ in range(8):

            if crc & 0x8000:
                crc = (crc << 1) ^ polynomial
            else:
                crc <<= 1

            crc &= 0xFFFF

    return crc

   