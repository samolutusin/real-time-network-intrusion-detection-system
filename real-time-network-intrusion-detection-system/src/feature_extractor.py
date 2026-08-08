from collections import defaultdict
from dataclasses import dataclass
import time

from scapy.layers.inet import IP, TCP, UDP

@dataclass
class Flow:
    first_seen: float
    last_seen: float
    packets: int = 0
    bytes: int = 0
    syn: int = 0
    ack: int = 0
    fin: int = 0
    rst: int = 0

class FlowTracker:
    def __init__(self, timeout=5.0):
        self.timeout = timeout
        self.flows = defaultdict(lambda: None)

    @staticmethod
    def key(packet):
        if not packet.haslayer(IP):
            return None

        ip = packet[IP]
        protocol = "OTHER"
        src_port = 0
        dst_port = 0

        if packet.haslayer(TCP):
            protocol = "TCP"
            src_port = int(packet[TCP].sport)
            dst_port = int(packet[TCP].dport)
        elif packet.haslayer(UDP):
            protocol = "UDP"
            src_port = int(packet[UDP].sport)
            dst_port = int(packet[UDP].dport)
        else:
            protocol = "ICMP"

        return (ip.src, ip.dst, protocol, src_port, dst_port)

    def update(self, packet):
        key = self.key(packet)
        if key is None:
            return None

        now = time.time()
        flow = self.flows[key]

        if flow is None:
            flow = Flow(first_seen=now, last_seen=now)
            self.flows[key] = flow

        flow.last_seen = now
        flow.packets += 1
        flow.bytes += len(packet)

        if packet.haslayer(TCP):
            flags = int(packet[TCP].flags)
            flow.syn += int(bool(flags & 0x02))
            flow.ack += int(bool(flags & 0x10))
            flow.fin += int(bool(flags & 0x01))
            flow.rst += int(bool(flags & 0x04))

        return key, flow

    def expired(self):
        now = time.time()
        expired = []

        for key, flow in list(self.flows.items()):
            if flow and now - flow.last_seen >= self.timeout:
                expired.append((key, flow))
                del self.flows[key]

        return expired

def flow_to_features(key, flow):
    src, dst, protocol, src_port, dst_port = key
    duration = max(flow.last_seen - flow.first_seen, 0.001)

    return {
        "duration": duration,
        "protocol": protocol,
        "src_port": src_port,
        "dst_port": dst_port,
        "packet_count": flow.packets,
        "byte_count": flow.bytes,
        "packets_per_second": flow.packets / duration,
        "bytes_per_second": flow.bytes / duration,
        "syn_count": flow.syn,
        "ack_count": flow.ack,
        "fin_count": flow.fin,
        "rst_count": flow.rst,
        "src_ip": src,
        "dst_ip": dst,
    }
