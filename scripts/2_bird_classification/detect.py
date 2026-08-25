"""Run HawkEars classification model on day 1 of the 2024-05-16 deployment
uses opensoundscape version 0.10.2

This script is provided for reference only, as the original dataset it was run
on is not included in the public repository.
"""

from opensoundscape.ml.bioacoustics_model_zoo import load

# note that in later opensoundscape versions, the bioacoustics_model_zoo was separated into its own package
from glob import glob
from pathlib import Path

# establish data and output paths
audio_dir = "REDACTED_SYNCED_AUDIO_PATH"
preds_save_dir = "REDACTED_SCORES_PATH"
Path(preds_save_dir).mkdir(exist_ok=True)
folders = glob(f"{audio_dir}/MSD*")


# Load HawkEars classification model
# this is equivalent to `m=bioacoustics_model_zoo.HawkEars_v010()` in 2026
m = load("HawkEars", force_reload=True)

# run classification on each folder of audio files
for f in folders:
    files = glob(f"{f}/20240516_*.WAV")
    save_dir = f"{preds_save_dir}/{Path(f).name}"
    Path(save_dir).mkdir(exist_ok=True)
    print(f"running HawkEars prediction on {len(files)} files from {f} on 2024-05-16")
    preds = m.predict(files, num_workers=12, batch_size=64)
    preds.to_csv(f"{save_dir}/{Path(f).name}_hawkears_preds_for_20240516.csv")
