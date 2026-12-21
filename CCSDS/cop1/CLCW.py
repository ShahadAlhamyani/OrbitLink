
#input FARM1
#output FOP1

class CLCW:

    def __init__(self,control_type = 0,clcw_version = 0,status_field = 0, 
        cop = 0,VCID = 0,reserved = 0,No_RF_Available = 0,
        No_Bit_Lock = 0,Lockout = 0,Wait = 0,Retransmit = 0,
        FARM_B_Counter = 0,Reserved_2 = 0,Report_Value = 0
    ):

        # 232.0-B-4 | 4.2.1.1.2
        self.control_type    = control_type #(ALWAYS ‘0’ FOR CLCW)  
        self.clcw_version    = clcw_version   
        self.status_field    = status_field   
        self.cop             = cop            
        self.VCID            = VCID           
        self.reserved        = reserved       
        self.No_RF_Available = No_RF_Available
        self.No_Bit_Lock     = No_Bit_Lock    
        self.Lockout         = Lockout        
        self.Wait            = Wait           
        self.Retransmit      = Retransmit     
        self.FARM_B_Counter  = FARM_B_Counter 
        self.Reserved_2      = Reserved_2     
        self.Report_Value    = Report_Value  # N(R)  


    
    def pack(self):


        #Packing | Encoding
        clcw_raw = 0
        clcw_raw |= (self.control_type & 0b1) << 31
        clcw_raw |= (self.clcw_version & 0b11) << 29  
        clcw_raw |= (self.status_field & 0x7) << 26
        clcw_raw |= (self.cop & 0b11) << 24  
        clcw_raw |= (self.VCID & 0x3f) << 18  
        clcw_raw |= (self.reserved & 0b11) << 16  
        clcw_raw |= (self.No_RF_Available & 0b1) << 15
        clcw_raw |= (self.No_Bit_Lock & 0b1) << 14
        clcw_raw |= (self.Lockout & 0b1) << 13
        clcw_raw |= (self.Wait & 0b1) << 12
        clcw_raw |= (self.Retransmit & 0b1) << 11   
        clcw_raw |= (self.FARM_B_Counter & 0b11) << 9
        clcw_raw |= (self.Reserved_2 & 0b1) << 8
        clcw_raw |= (self.Report_Value & 0xff) 

        return clcw_raw    


    def unpack(self,clcw_raw):
    
        #Decoding | Unpacking
        self.control_type    = (clcw_raw >> 31) & 0b1
        self.clcw_version    = (clcw_raw >> 29) & 0b11
        self.status_field    = (clcw_raw >> 26) & 0x7
        self.cop             = (clcw_raw >> 24) & 0b11
        self.VCID            = (clcw_raw >> 18) & 0x3f
        self.reserved        = (clcw_raw >> 16) & 0b11
        self.No_RF_Available = (clcw_raw >> 15) & 0b1
        self.No_Bit_Lock     = (clcw_raw >> 14) & 0b1
        self.Lockout         = (clcw_raw >> 13) & 0b1
        self.Wait            = (clcw_raw >> 12) & 0b1
        self.Retransmit      = (clcw_raw >> 11) & 0b1
        self.FARM_B_Counter  = (clcw_raw >> 9) & 0b11
        self.Reserved_2      = (clcw_raw >> 8) & 0b1
        self.Report_Value    = clcw_raw & 0xff #report/N(R) for FOP


    def validation(self):

        if self.control_type !=0 or self.clcw_version !=0:
            print("Invalid: Control type or Version must be 0")
            return False

        if self.reserved  !=0 or self.Reserved_2 !=0:
            print("Invalid: Reserved bits must be 0")
            return False


        if not (0 <= self.VCID <= 0x3f):
            print("Invalid: VCID out of range (0-63)")
            return False

        if not (0 <= self.Report_Value <= 0xff):
            print("Invalid: Report_Value out of range (0-255)")
            return False
        
        if self.No_RF_Available == 1 and self.No_Bit_Lock == 0:
            print("Invalid: No_RF_Available is 1 but No_Bit_Lock is 0")
            return False

        return True 




# # ==============================================================================
# # CLCW Unit Verification Suite 
# # ==============================================================================
# if __name__ == "__main__":
#     print("--- STARTING CLCW TESTS ---")

#     # 1. Test Packing & Unpacking Consistency
#     tx = CLCW(
#         control_type=0,
#         clcw_version=0,
#         cop=1,
#         VCID=12,
#         No_RF_Available=0,
#         No_Bit_Lock=0,
#         Lockout=0,
#         Wait=1,
#         Retransmit=1,
#         Report_Value=105
#     )

#     raw_data = tx.pack()
#     rx = CLCW()
#     rx.unpack(raw_data)

#     assert rx.VCID == 12, "FAIL: VCID mismatch"
#     assert rx.Wait == 1, "FAIL: Wait bit mismatch"
#     assert rx.Retransmit == 1, "FAIL: Retransmit bit mismatch"
#     assert rx.Report_Value == 105, "FAIL: Report_Value mismatch"
#     print("[PASS] Pack / Unpack Round-trip")

#     # 2. Test Valid Data Validation
#     assert rx.validation() is True, "FAIL: Valid CLCW rejected"
#     print("[PASS] Validation - Standard Valid CLCW")

#     # 3. Test Invalid Control Type
#     invalid_control = CLCW(control_type=1)
#     assert invalid_control.validation() is False, "FAIL: Invalid control_type allowed"
#     print("[PASS] Validation - Rejects Control Type != 0")

#     # 4. Test Invalid VCID Boundary
#     invalid_vcid = CLCW(VCID=100)
#     assert invalid_vcid.validation() is False, "FAIL: Out-of-bounds VCID allowed"
#     print("[PASS] Validation - Rejects VCID > 63")

#     # 5. Test Physical Inconsistency (No_RF=1 with No_Bit_Lock=0)
#     invalid_rf = CLCW(No_RF_Available=1, No_Bit_Lock=0)
#     assert invalid_rf.validation() is False, "FAIL: Physical inconsistency allowed"
#     print("[PASS] Validation - Rejects Physical RF/Bit-Lock mismatch")

#     print("\n--- ALL TESTS PASSED SUCCESSFULLY ---")

#case scenario test for pack and unpack is PASSED
if __name__ == "__main__":

    clcw = CLCW(
        control_type=0,
        clcw_version=1,
        status_field=5,
        cop=2,
        VCID=42,
        reserved=0,
        No_RF_Available=1,
        No_Bit_Lock=0,
        Lockout=1,
        Wait=0,
        Retransmit=1,
        FARM_B_Counter=2,
        Reserved_2=0,
        Report_Value=100
    )
    raw = clcw.pack()
    print(raw)
    print(hex(raw))

    decoded = CLCW()
    decoded.unpack(raw)

    print(decoded.VCID)
    print(decoded.Wait)
    print(decoded.Retransmit)
    print(decoded.Report_Value)