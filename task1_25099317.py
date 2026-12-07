#!/usr/bin/env python3
"""Task 1: two WPA2 access points, STA1 mobility, and UDP on port 5651."""

from mininet.log import setLogLevel
from mn_wifi.cli import CLI
from mn_wifi.net import Mininet_wifi

STUDENT_ID = "25099317"
STA1_IP = "192.168.187.1"
UDP_IP = "192.168.187.2"
UDP_PORT = 5651


def run():
    net = Mininet_wifi(ac_method="ssf")
    ap_settings = dict(
        ssid=STUDENT_ID, passwd=STUDENT_ID, encrypt="wpa2", mode="g",
        model="DI524", range=40, failMode="standalone",
    )
    try:
        ap1 = net.addAccessPoint(
            "ap1", channel="1", position="20,50,0",
            mac="00:00:00:00:00:11", **ap_settings
        )
        ap2 = net.addAccessPoint(
            "ap2", channel="6", position="80,50,0",
            mac="00:00:00:00:00:12", **ap_settings
        )
        sta1 = net.addStation(
            "sta1", ip=STA1_IP + "/24", mac="00:00:00:00:00:21",
            passwd=STUDENT_ID, encrypt="wpa2", position="30,50,0",
            min_v=1, max_v=5,
        )
        udp = net.addStation(
            "UDP", ip=UDP_IP + "/24", mac="00:00:00:00:00:22",
            passwd=STUDENT_ID, encrypt="wpa2", position="80,45,0",
        )

        net.setPropagationModel(model="logDistance", exp=3)
        net.configureNodes()
        net.addLink(sta1, ap1)
        net.addLink(udp, ap2)
        net.addLink(ap1, ap2)
        net.plotGraph(max_x=100, max_y=100)

        # Register the movement before build() so Mininet starts the schedule.
        net.startMobility(time=0, mob_rep=1, reverse=False)
        net.mobility(sta1, "start", time=10, position="30,50,0")
        net.mobility(sta1, "stop", time=20, position="70,50,0")
        net.stopMobility(time=21)
        net.build()
        ap1.start([])
        ap2.start([])

        print("UDP server: iperf -s -u -p {} -i 1".format(UDP_PORT))
        print("STA1 client: iperf -c {} -u -p {} -b 10M -t 120 -i 1".format(
            UDP_IP, UDP_PORT
        ))
        CLI(net)
    finally:
        net.stop()


if __name__ == "__main__":
    setLogLevel("info")
    run()
