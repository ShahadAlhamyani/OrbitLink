

def read_stream_file(filename):
    with open(filename, "r") as f:
        hex_data = f.read().strip() #reading string
    data = bytes.fromhex(hex_data) #convert hex string → raw bytes
    return data