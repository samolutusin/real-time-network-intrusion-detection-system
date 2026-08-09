from pathlib import Path
import numpy as np
import pandas as pd

from config import RAW_DATA, RANDOM_STATE

def main(n_samples=6000):
    rng = np.random.default_rng(RANDOM_STATE)
    rows = []

    protocols = ["TCP", "UDP", "ICMP"]

    for _ in range(n_samples):
        attack = rng.random() < 0.30
        protocol = rng.choice(protocols, p=[0.62, 0.30, 0.08])

        if attack:
            duration = rng.exponential(1.5)
            packet_count = int(rng.integers(40, 700))
            byte_count = int(packet_count * rng.integers(45, 900))
            dst_port = int(rng.choice([22, 23, 80, 443, 445, 3389, 8080]))
            src_port = int(rng.integers(1024, 65535))
            syn = int(rng.integers(3, 35))
            ack = int(rng.integers(0, max(1, packet_count // 3)))
            fin = int(rng.integers(0, 4))
            rst = int(rng.integers(0, 10))
        else:
            duration = rng.exponential(8.0) + 0.2
            packet_count = int(rng.integers(2, 180))
            byte_count = int(packet_count * rng.integers(60, 1400))
            dst_port = int(rng.choice([53, 80, 123, 443, 587, 993, 995]))
            src_port = int(rng.integers(1024, 65535))
            syn = int(rng.integers(0, 3))
            ack = int(rng.integers(0, max(1, packet_count // 2)))
            fin = int(rng.integers(0, 5))
            rst = int(rng.integers(0, 3))

        duration = max(duration, 0.05)
        pps = packet_count / duration
        bps = byte_count / duration

        rows.append({
            "duration": round(duration, 4),
            "protocol": protocol,
            "src_port": src_port,
            "dst_port": dst_port,
            "packet_count": packet_count,
            "byte_count": byte_count,
            "packets_per_second": round(pps, 4),
            "bytes_per_second": round(bps, 4),
            "syn_count": syn,
            "ack_count": ack,
            "fin_count": fin,
            "rst_count": rst,
            "label": "ATTACK" if attack else "BENIGN",
        })

    df = pd.DataFrame(rows)
    RAW_DATA.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(RAW_DATA, index=False)
    print(f"Created {len(df):,} records: {RAW_DATA}")

if __name__ == "__main__":
    main()
