import subprocess
import sys

commands = [
    [sys.executable, "src/generate_demo_data.py"],
    [sys.executable, "src/preprocess.py"],
    [sys.executable, "src/train_model.py"],
    [sys.executable, "src/evaluate_model.py"],
]

for command in commands:
    print("\n$", " ".join(command))
    subprocess.run(command, check=True)

print("\nPipeline completed successfully.")
print("Start dashboard with: streamlit run dashboard.py")
print("Start passive IDS with: python src/realtime_detector.py")
