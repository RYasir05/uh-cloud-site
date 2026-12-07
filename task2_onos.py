#!/usr/bin/env python3
"""Task 2 seven-switch ring controlled by ONOS."""

from argparse import ArgumentParser

from mininet.cli import CLI
from mininet.log import setLogLevel
from mininet.net import Mininet
from mininet.node import OVSSwitch, RemoteController


def run(controller_ip, controller_port):
    net = Mininet(controller=None, switch=OVSSwitch, build=False)
    try:
        net.addController(
            "onos", controller=RemoteController, ip=controller_ip, port=controller_port
        )
        switches = [
            net.addSwitch("s{}".format(i), protocols="OpenFlow13", failMode="secure")
            for i in range(1, 8)
        ]
        for index, switch in enumerate(switches):
            net.addLink(switch, switches[(index + 1) % len(switches)])

        endpoints = ["h1", "h2", "h3", "h4", "h5", "h6", "srv1", "srv2"]
        for index, name in enumerate(endpoints, start=1):
            host = net.addHost(
                name, ip="172.16.0.{}/16".format(index),
                mac="02:00:00:00:02:{:02x}".format(index)
            )
            net.addLink(host, switches[min(index, 7) - 1])

        net.start()
        print("Server 1 is srv1 at 172.16.0.7. H1 is h1 at 172.16.0.1.")
        print("Wait for ONOS to discover the ring before testing connectivity.")
        CLI(net)
    finally:
        net.stop()


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--controller-ip", default="127.0.0.1")
    parser.add_argument("--controller-port", type=int, default=6653)
    args = parser.parse_args()
    setLogLevel("info")
    run(args.controller_ip, args.controller_port)
