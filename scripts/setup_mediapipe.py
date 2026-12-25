"""Download the original MediaPipe Hands version used by ISLens."""
from pathlib import Path
from urllib.request import urlretrieve

VERSION = "0.4.1675469240"
ASSETS = ['hand_landmark_full.tflite', 'hand_landmark_lite.tflite', 'hands.binarypb', 'hands.js', 'hands_solution_packed_assets.data', 'hands_solution_packed_assets_loader.js', 'hands_solution_simd_wasm_bin.data', 'hands_solution_simd_wasm_bin.js', 'hands_solution_simd_wasm_bin.wasm', 'hands_solution_wasm_bin.js', 'hands_solution_wasm_bin.wasm']
DEST = Path(__file__).resolve().parents[1] / "extension" / "vendor" / "mediapipe"

def main():
    DEST.mkdir(parents=True, exist_ok=True)
    for asset in ASSETS:
        print(f"Downloading {asset}")
        urlretrieve(f"https://cdn.jsdelivr.net/npm/@mediapipe/hands@{VERSION}/{asset}", DEST / asset)
    print("MediaPipe setup complete.")

if __name__ == "__main__":
    main()
