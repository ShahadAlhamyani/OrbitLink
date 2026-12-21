
def compare(original_data,recovered_data):


    print("\n========== ORIGINAL DATA ==========")
    print("Bytes :", original_data)
    print("Hex   :", original_data.hex(" "))
    print("Bits  :", " ".join(f"{byte:08b}" for byte in original_data))
    
    print("\n========== RECOVERED DATA ==========")
    print("Bytes :", recovered_data)
    print("Hex   :", recovered_data.hex(" "))
    print("Bits  :", " ".join(f"{byte:08b}" for byte in recovered_data))
    
   
    print("\n========== COMPARISON ==========")
    if original_data == recovered_data:
        print(
            "✅ ORIGINAL DATA == RECOVERED DATA"
        )
        print(
            "✅ VERSION 2 VERIFIED"
        )
    else:
        print(
            "❌ ORIGINAL DATA != RECOVERED DATA"
        )
        print(
            "❌ VERSION 2 NOT VERIFIED"
        )
    print(
        "\n===================================="
    )