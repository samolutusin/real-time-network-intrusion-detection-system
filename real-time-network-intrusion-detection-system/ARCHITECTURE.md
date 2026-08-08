# System Architecture

## High-Level Design

```text
                 +----------------------+
                 | Network / PCAP Input |
                 +----------+-----------+
                            |
                            v
                 +----------------------+
                 | Packet Capture       |
                 | Scapy                |
                 +----------+-----------+
                            |
                            v
                 +----------------------+
                 | Flow Aggregation     |
                 +----------+-----------+
                            |
                            v
                 +----------------------+
                 | Feature Extraction   |
                 +----------+-----------+
                            |
                            v
                 +----------------------+
                 | Saved ML Pipeline     |
                 | Preprocessor + RF     |
                 +----------+-----------+
                            |
                    +-------+-------+
                    |               |
                 BENIGN           ATTACK
                    |               |
                    +-------+-------+
                            |
                            v
                 +----------------------+
                 | Alert Logger         |
                 +----------+-----------+
                            |
                            v
                 +----------------------+
                 | Streamlit Dashboard  |
                 +----------------------+
```

## Components

### 1. Data Layer

Contains raw and processed network-flow data.

### 2. Preprocessing Layer

Responsible for cleaning data and preparing numerical/categorical features.

### 3. Machine Learning Layer

Random Forest is trained using labeled network-flow data.

### 4. Detection Layer

The real-time detector creates flow records from observed packets and submits them to the trained pipeline.

### 5. Alert Layer

Predictions classified as attacks are recorded in a JSON Lines log.

### 6. Presentation Layer

Streamlit provides a lightweight SOC-style dashboard.

## Detection Flow

```text
Packet
  ↓
Identify 5-tuple
  ↓
Update flow state
  ↓
Flow timeout / packet threshold
  ↓
Calculate features
  ↓
ML prediction
  ↓
Confidence score
  ↓
Log alert
```
