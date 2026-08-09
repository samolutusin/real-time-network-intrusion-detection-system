import argparse
import sys
from pathlib import Path

import joblib
import pandas as pd
from scapy.all import sniff

from config import MODEL_PATH, ALERT_LOG, ALL_FEATURES
from feature_extractor import FlowTracker, flow_to_features
from utils import log_alert, utc_timestamp

def run(interface=None, timeout=5):
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "Model not found. Run generate_demo_data.py, preprocess.py and train_model.py first."
        )

    model = joblib.load(MODEL_PATH)
    tracker = FlowTracker(timeout=timeout)

    print("Passive IDS started.")
    print("Press Ctrl+C to stop.")

    def process(packet):
        tracker.update(packet)

        for key, flow in tracker.expired():
            features = flow_to_features(key, flow)
            X = pd.DataFrame([{k: features[k] for k in ALL_FEATURES}])

            prediction = model.predict(X)[0]
            probability = float(max(model.predict_proba(X)[0]))

            if prediction == "ATTACK":
                record = {
                    "timestamp": utc_timestamp(),
                    "prediction": prediction,
                    "confidence": round(probability, 4),
                    "src_ip": features["src_ip"],
                    "dst_ip": features["dst_ip"],
                    "protocol": features["protocol"],
                    "src_port": features["src_port"],
                    "dst_port": features["dst_port"],
                    "packet_count": features["packet_count"],
                    "byte_count": features["byte_count"],
                }
                log_alert(ALERT_LOG, record)
                print(
                    f"[ALERT] {record['timestamp']} | "
                    f"{record['src_ip']} -> {record['dst_ip']} | "
                    f"{record['protocol']} | confidence={record['confidence']}"
                )

    try:
        sniff(iface=interface, prn=process, store=False)
    except PermissionError:
        print("Permission denied. Run with appropriate packet-capture privileges.")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nIDS stopped.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Passive real-time ML network IDS")
    parser.add_argument("--interface", default=None, help="Network interface to monitor")
    parser.add_argument("--timeout", type=float, default=5.0)
    args = parser.parse_args()

    run(args.interface, args.timeout)
