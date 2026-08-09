# Real-Time Network Intrusion Detection System (ML + Random Forest)

A portfolio-ready cybersecurity project that detects suspicious network activity using **Python, machine learning, traffic analysis, and Random Forest classification**.

> **Important:** This repository is designed for defensive security research and authorized lab environments. The included real-time monitor performs passive packet capture and classification; it does not launch attacks.

## Project Overview

Traditional intrusion detection systems often depend heavily on signatures and manually maintained rules. This project demonstrates a machine-learning approach in which network traffic is converted into measurable features and a trained Random Forest model predicts whether a network flow is **BENIGN** or **ATTACK**.

### Core capabilities

- Network-flow feature extraction
- Data preprocessing and validation
- Random Forest model training
- Model evaluation with precision, recall, F1-score and confusion matrix
- Feature-importance analysis
- Model persistence with Joblib
- Passive real-time packet/flow monitoring
- Streamlit security dashboard
- JSON/CSV alert logging
- Unit tests for core components

## Architecture

```text
                    ┌──────────────────────┐
                    │ Network Traffic      │
                    │ PCAP / Live Packets  │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ Flow Feature         │
                    │ Extraction            │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ Preprocessing         │
                    │ Validation / Scaling  │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ Random Forest        │
                    │ Classifier            │
                    └──────────┬───────────┘
                               │
                 ┌─────────────┴─────────────┐
                 ▼                           ▼
        ┌────────────────┐          ┌─────────────────┐
        │ BENIGN         │          │ ATTACK          │
        └────────────────┘          └────────┬────────┘
                                             │
                                             ▼
                                    ┌─────────────────┐
                                    │ Alert Logging   │
                                    │ Dashboard       │
                                    └─────────────────┘
```

## Project Structure

```text
real-time-network-intrusion-detection-system/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│   └── .gitkeep
│
├── reports/
│   ├── .gitkeep
│   └── sample_alerts.json
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── generate_demo_data.py
│   ├── preprocess.py
│   ├── train_model.py
│   ├── evaluate_model.py
│   ├── feature_extractor.py
│   ├── realtime_detector.py
│   └── utils.py
│
├── tests/
│   ├── test_preprocess.py
│   └── test_feature_extractor.py
│
├── dashboard.py
├── requirements.txt
├── .gitignore
├── LICENSE
├── SECURITY.md
├── ARCHITECTURE.md
├── PROJECT_REPORT.md
└── README.md
```

# 1. Learning Objectives

By completing this project, you should be able to:

1. Explain the purpose of an Intrusion Detection System.
2. Distinguish network traffic features from labels.
3. Clean and validate a network dataset.
4. Split data into training and testing sets without leakage.
5. Train a Random Forest classifier.
6. Evaluate an IDS using security-relevant metrics.
7. Save and reload a trained model.
8. Convert observed traffic into flow-level features.
9. Perform passive real-time inference.
10. Log and visualize security alerts.

# 2. Technology Stack

- Python 3.10+
- pandas
- NumPy
- scikit-learn
- joblib
- matplotlib
- seaborn
- Scapy
- Streamlit

# 3. Step-by-Step Implementation

## Phase 1 — Create the project

```bash
git clone <YOUR-GITHUB-REPOSITORY-URL>
cd real-time-network-intrusion-detection-system
```

Create a virtual environment:

### Windows

```powershell
python -m venv .venv
.venv\Scripts\activate
```

### Linux/macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Phase 2 — Generate a reproducible demonstration dataset

For immediate portfolio demonstration, the repository includes a synthetic network-flow generator. This avoids committing a large public cybersecurity dataset to GitHub.

Run:

```bash
python src/generate_demo_data.py
```

The script creates:

```text
data/raw/demo_network_flows.csv
```

The demonstration dataset contains flow-level features such as:

- duration
- protocol
- source/destination ports
- packet count
- byte count
- packet rate
- byte rate
- TCP flag counts
- label

**Portfolio note:** synthetic data is used only to make the repository reproducible. For a research-grade implementation, replace it with a public benchmark dataset such as CICIDS2017, UNSW-NB15, or another appropriately licensed dataset and document its provenance.

## Phase 3 — Preprocess the data

Run:

```bash
python src/preprocess.py
```

The preprocessing stage:

1. Loads the CSV.
2. Removes duplicate records.
3. Handles missing values.
4. Validates required columns.
5. Encodes categorical protocol values.
6. Separates features from labels.
7. Saves the processed dataset.

## Phase 4 — Train the Random Forest model

Run:

```bash
python src/train_model.py
```

The training pipeline:

1. Loads processed data.
2. Separates X and y.
3. Performs a stratified train/test split.
4. Builds a preprocessing pipeline.
5. Trains Random Forest.
6. Saves the complete pipeline to:

```text
models/random_forest_ids.joblib
```

Why Random Forest?

- Handles nonlinear relationships well.
- Works with mixed feature types after preprocessing.
- Provides feature-importance information.
- Performs well on many tabular classification problems.
- Is relatively interpretable compared with many deep-learning approaches.

## Phase 5 — Evaluate the model

Run:

```bash
python src/evaluate_model.py
```

The evaluation produces:

```text
reports/classification_report.txt
reports/confusion_matrix.png
reports/feature_importance.png
```

Important IDS metrics:

### Precision

Of the traffic predicted as attacks, how much was actually malicious?

### Recall

Of the malicious traffic present, how much did the IDS detect?

### F1-score

Balances precision and recall.

### False positives

Legitimate traffic incorrectly classified as malicious. In a SOC, excessive false positives can create alert fatigue.

### False negatives

Malicious traffic incorrectly classified as benign. This is especially important because missed attacks can represent security incidents.

## Phase 6 — Test the feature extractor

Run:

```bash
pytest -q
```

The tests verify that flow features are generated consistently and that the preprocessing logic behaves as expected.

## Phase 7 — Run passive real-time detection

The live detector uses Scapy to observe packets on an interface and aggregate them into short-lived flows.

List interfaces:

```bash
python -c "from scapy.all import get_if_list; print(get_if_list())"
```

Start monitoring:

```bash
python src/realtime_detector.py
```

Or specify an interface:

```bash
python src/realtime_detector.py --interface "Wi-Fi"
```

Linux example:

```bash
sudo python src/realtime_detector.py --interface eth0
```

The detector:

1. Captures packets.
2. Groups packets into network flows.
3. Calculates flow features.
4. Sends features to the saved Random Forest pipeline.
5. Generates a prediction.
6. Logs suspicious flows.
7. Prints alerts to the console.

### Example alert

```text
[ALERT] 2026-08-08T15:30:21Z
Prediction: ATTACK
Source: 192.168.1.25
Destination: 192.168.1.10
Protocol: TCP
Confidence: 0.94
```

Only monitor networks and devices you own or are explicitly authorized to assess.

## Phase 8 — Launch the dashboard

After generating model output and alerts:

```bash
streamlit run dashboard.py
```

The dashboard displays:

- Total flows
- Benign flows
- Attack predictions
- Attack percentage
- Recent alerts
- Prediction distribution
- Alert history

## Phase 9 — Document the project

Your GitHub repository should contain evidence of the work:

- Dataset description
- Data preprocessing approach
- Model architecture
- Training configuration
- Evaluation metrics
- Confusion matrix
- Feature-importance chart
- Sample alerts
- Screenshots of the dashboard
- Limitations
- Ethical/security considerations

# 4. Dataset Strategy

This repository deliberately does **not** bundle a large third-party dataset.

For a stronger research version, use a recognized intrusion-detection dataset such as:

- CICIDS2017
- UNSW-NB15
- NSL-KDD

When replacing the demo dataset:

1. Download the dataset from its official/reputable source.
2. Record the dataset name and version.
3. Record the source URL in your report.
4. Do not redistribute data if its license prohibits redistribution.
5. Map the dataset's columns to the features expected by the project.
6. Explain any feature engineering and label mapping.
7. Re-run training and evaluation.
8. Report the actual results rather than inventing metrics.

# 5. GitHub Evidence Checklist

A strong portfolio repository should show the process, not only the final code.

### Recommended screenshots

```text
screenshots/
├── model-training.png
├── confusion-matrix.png
├── feature-importance.png
├── realtime-alert.png
└── dashboard.png
```

### Recommended GitHub commits

```text
Initial project structure
Add reproducible demo dataset generator
Implement preprocessing pipeline
Train Random Forest IDS model
Add model evaluation and visualizations
Add passive real-time flow monitor
Add Streamlit dashboard
Add automated tests
Improve documentation
```

# 6. Portfolio Description

Use this short description on GitHub:

> Developed a Python-based Real-Time Network Intrusion Detection System using machine learning and Random Forest. The project processes network-flow features, trains and evaluates an intrusion classifier, performs passive real-time inference, and generates security alerts through a Streamlit dashboard. Demonstrates practical skills in network security, traffic analysis, data preprocessing, machine learning, threat detection, and security automation.

# 7. Important Limitations

This project is a portfolio/educational IDS and should not be presented as a production-grade enterprise detection platform.

Key limitations include:

- Flow-based features may not capture every attack characteristic.
- Model performance depends heavily on training-data quality.
- Synthetic demonstration data does not represent the full complexity of real enterprise traffic.
- Concept drift can reduce model performance over time.
- Encrypted traffic limits visibility into payload-level indicators.
- A production IDS would require stronger flow management, model monitoring, centralized logging, alert correlation, authentication, access control, and operational testing.

# 8. Future Enhancements

Possible next versions:

- CICIDS2017/UNSW-NB15 training pipeline
- XGBoost comparison
- Isolation Forest for anomaly detection
- SHAP explainability
- PCAP ingestion
- Zeek integration
- Suricata integration
- Elasticsearch/Splunk integration
- Email/Telegram/SOC notifications
- Docker deployment
- Model drift monitoring
- REST API for inference
- Role-based dashboard access

# 9. Responsible Use

Use this project only for:

- Your own network
- Authorized penetration-testing labs
- Educational environments
- Systems for which you have explicit permission

The real-time component is passive monitoring and classification. It does not perform exploitation, denial-of-service, credential theft, or unauthorized access.

## Project Demonstration

### 1. Model Training

The Random Forest intrusion detection model was trained using engineered network-flow features.

![Model Training](screenshots/01-training.png)

### 2. Model Evaluation

The trained model was evaluated using precision, recall, F1-score and other classification metrics.

![Model Evaluation](screenshots/02-evaluation.png)

### 3. Confusion Matrix

The confusion matrix provides a visual representation of the model's classification performance.

![Confusion Matrix](screenshots/03-confusion-matrix.png)

### 4. Feature Importance

Random Forest feature-importance analysis was used to identify the network-flow characteristics contributing most to the model's decisions.

![Feature Importance](screenshots/04-feature-importance.png)

### 5. Real-Time Intrusion Detection

The system performs passive network monitoring and uses the trained machine-learning model to classify observed network flows.

![Real-Time Alert](screenshots/05-realtime-alert.png)

### 6. Security Dashboard

A Streamlit dashboard provides a visual interface for reviewing detected security alerts.

![IDS Dashboard](screenshots/06-dashboard.jpeg)