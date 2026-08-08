from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW_DATA = ROOT / "data" / "raw" / "demo_network_flows.csv"
PROCESSED_DATA = ROOT / "data" / "processed" / "processed_flows.csv"
MODEL_PATH = ROOT / "models" / "random_forest_ids.joblib"
REPORT_DIR = ROOT / "reports"
ALERT_LOG = REPORT_DIR / "alerts.jsonl"

RANDOM_STATE = 42

NUMERIC_FEATURES = [
    "duration",
    "src_port",
    "dst_port",
    "packet_count",
    "byte_count",
    "packets_per_second",
    "bytes_per_second",
    "syn_count",
    "ack_count",
    "fin_count",
    "rst_count",
]

CATEGORICAL_FEATURES = ["protocol"]
TARGET = "label"

ALL_FEATURES = NUMERIC_FEATURES + CATEGORICAL_FEATURES
