import pandas as pd
from pathlib import Path

def test_demo_schema():
    path = Path("data/raw/demo_network_flows.csv")
    if not path.exists():
        return

    df = pd.read_csv(path)
    required = {
        "duration", "protocol", "src_port", "dst_port",
        "packet_count", "byte_count", "packets_per_second",
        "bytes_per_second", "syn_count", "ack_count",
        "fin_count", "rst_count", "label"
    }
    assert required.issubset(df.columns)
    assert set(df["label"].unique()).issubset({"BENIGN", "ATTACK"})
