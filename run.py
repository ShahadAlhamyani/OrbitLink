from satellite import Satellite
from ground_station import GroundStation
from interface import Interface


def main():

    satellite = Satellite(name="CubeSat")
    ground_station = GroundStation()
    interface = Interface()

    interface.connect_satellite(satellite)
    interface.connect_ground_station(ground_station)

    # =========================
    # TM — Downlink
    # =========================

    # stream_data = satellite.get_split_packet_stream()
    # ground_station.process_downlink_stream(stream_data)


if __name__ == "__main__":
    main()