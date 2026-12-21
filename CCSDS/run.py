from integration.satellite import Satellite
from integration.ground_station import GroundStation
from integration.interface import Interface



def main():

    # System Initialization
    interface = Interface()
    satellite = Satellite(interface, name="CubeSat")
    ground_station = GroundStation(interface)

    # Object Connections
    interface.connect_satellite(satellite)
    interface.connect_ground_station(ground_station)

    # +++++++++++uplink ad 
    # print("========== AD SERVICE INITIALIZATION ==========")
    # # AD Service Initialization for Uplink 
    # ground_station.management.send_directive({"type": "init_ad_without_clcw_check"})

    # print("\n========== TC UPLINK — AD ==========")
    # # Uplink — AD Transmission
    # fdu = bytes.fromhex("10 01 C0 00 00 00 01")
    
    # # Uplink TC
    # ground_station.higher.send_fdu(fdu)
    # ground_station.lower.send_lower_layer_response("AD_Accept")
    # ++++++++++++++++

    #++++++++bd
    # print("\n========== TC UPLINK — BD ==========")
    # # Uplink — BD Transmission
    # fdu_bd = bytes.fromhex("10 01 C0 01 00 00 01")

    # # Uplink TC
    # ground_station.higher.send_fdu(fdu_bd, "BD")
    # ground_station.lower.send_lower_layer_response("BD_Accept")

    # #++++++++++++bc unlock
    # print("========== AD SERVICE TERMINATION ==========")

    # # Terminate AD Service
    # ground_station.management.send_directive({"type": "terminate_ad"})

    # print("\n========== TC UPLINK — BC UNLOCK ==========")

    # # Uplink — BC Unlock
    # ground_station.management.send_directive({"type": "init_ad_with_unlock"})
    # ground_station.lower.send_lower_layer_response("BC_Accept")

        
    # #+++++++++bc set vr
    # print("========== AD SERVICE TERMINATION ==========")

    # # Terminate AD Service
    # ground_station.management.send_directive({"type": "terminate_ad"})

    # print("\n========== TC UPLINK — BC SET V(R) ==========")

    # # Uplink — BC Set V(R)
    # ground_station.management.send_directive({"type": "init_ad_with_set_vr","value": 5})
    # ground_station.lower.send_lower_layer_response("BC_Accept")




    # #+++++++++downlink
    # print("========== TM DOWNLINK — IDLE FRAME ==========")

    # satellite.send_tm(data_field=bytes(26),first_header_pointer=2046)


    # print("\n========== TM DOWNLINK — TELEMETRY ==========")

    # telemetry_packet = bytes.fromhex("00 64 C0 00 00 03 19 32 0E 74")
    # idle_packet = bytes.fromhex("07 FF C0 00 00 09") + bytes(10)
    # data_field = telemetry_packet + idle_packet
    # satellite.send_tm(data_field=data_field,first_header_pointer=0)


    print("========== COP-1 CLOSED LOOP — AD ==========")

    # AD Service Initialization
    ground_station.management.send_directive({"type": "init_ad_without_clcw_check"})

    # TC Uplink
    fdu = bytes.fromhex("10 01 C0 00 00 00 01")
    ground_station.higher.send_fdu(fdu)
    ground_station.lower.send_lower_layer_response("AD_Accept")

    # TM Downlink — CLCW Feedback
    satellite.send_tm(data_field=bytes(26),first_header_pointer=2046)

    # Final Verification
    print("V(S):", ground_station.fop.Transmitter_Frame_Sequence_Number)
    print("V(R):", satellite.farm.VR)
    print("NN(R):", ground_station.fop.Expected_Acknowledgement_Frame_Sequence_Number)
    print("Sent Queue:", ground_station.fop.Sent_Queue)
    print("AD_Out_Flag:", ground_station.fop.AD_Out_Flag)
    print("FOP State:", ground_station.fop.State)

    assert ground_station.fop.Transmitter_Frame_Sequence_Number == 1
    assert satellite.farm.VR == 1
    assert ground_station.fop.Expected_Acknowledgement_Frame_Sequence_Number == 1
    assert ground_station.fop.Sent_Queue == [None] * 4
    assert ground_station.fop.AD_Out_Flag == "Ready"
    assert ground_station.fop.State == "S1"

    print("[TEST] COP-1 Closed Loop PASSED")


if __name__ == "__main__":
    main()
