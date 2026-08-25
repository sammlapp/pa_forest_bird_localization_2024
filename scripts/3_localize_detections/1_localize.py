# localize loca2024grid1 detections with event filters
# use local localization module with patch of localization module from OpenSoundscape v0.10.2
from localization import SynchronizedRecorderArray

import numpy as np
import pandas as pd
from glob import glob
from pathlib import Path
from time import time as timer
from tqdm.autonotebook import tqdm
import json
import warnings

# configure paths
pickled_detections = "REDACTED_AGG_SCORES_PATH/dets_loca2024grid1_thresh-1.pkl"
audio_files = glob(f"REDACTED_SYNCED_AUDIO_PATH/*/*.WAV")
# save json of SpatialEvents here:
out_dir = f"REDACTED_EVENTS_PATH"
Path(out_dir).mkdir(exist_ok=True, parents=True)
recorder_locations = pd.read_csv(
    "../resources/recorder_positions_simple.csv", index_col="receiver_id"
)

# localization parameters
min_n_receivers = 5
max_receiver_dist = 40
cc_threshold = 0.02  # 0
skip_if_json_exists = True

file_position_df = pd.DataFrame({"file": audio_files})
file_position_df["card"] = file_position_df["file"].apply(lambda x: Path(x).parent.stem)

# add coordinates to a table listing every audio file
file_position_df[["x", "y", "z"]] = [
    recorder_locations.loc[c][["utm_e", "utm_n", "elevation"]]
    for c in file_position_df["card"]
]
# format to match expectation of SynchronizedRecorderArray file_coords argument:
# index=file path, columns = x,y,(optional z) position
file_coords = file_position_df.set_index("file")[["x", "y", "z"]]

# load detections saved as sparse df
detections = pd.read_pickle(pickled_detections)
sp_counts = detections.astype(int).sum()
# skip species if < min_n_receivers detections
sp_list = sp_counts[sp_counts > min_n_receivers].index.values

species_freq_ranges = pd.read_csv("../resources/species_freq_ranges.csv").set_index(
    "english_common"
)
bandpass_ranges = {
    sp: [species_freq_ranges.at[sp, "low_f"], species_freq_ranges.at[sp, "high_f"]]
    for sp in detections.columns
}

# warn if species missing bandpass ranges:
sp_missing_f_range = [
    s
    for s in sp_list
    if np.isnan(bandpass_ranges[s][0]) or bandpass_ranges[s][0] is None
]
if len(sp_missing_f_range) > 0:
    warnings.warn(
        f"{len(sp_missing_f_range)} classes have detections but bandpass range is unspecified: \n{sp_missing_f_range}"
    )

# create relative positions, to avoid possible numeric convergence issues w/UTM vs elevation
for c in file_coords.columns:
    file_coords[c] = file_coords[c] - file_coords[c].min()

t0 = timer()
array = SynchronizedRecorderArray(file_coords)
for sp in tqdm(sp_list):
    out_file = out_dir + f'loca2024grid1_{sp.replace(" ", "_")}_localized_events.json'
    if Path(out_file).exists() and skip_if_json_exists:
        continue
    if bandpass_ranges[sp][0] is None or np.isnan(bandpass_ranges[sp][0]):
        continue  # we'll just skip these classes for now?
    print(f"now localizing {sp} detections")
    localized_events, unlocalized_events = array.localize_detections(
        detections=detections[[sp]],
        max_receiver_dist=max_receiver_dist,
        min_n_receivers=min_n_receivers,
        bandpass_ranges=bandpass_ranges,
        return_unlocalized=True,
        cc_threshold=cc_threshold,
        localization_algorithm="soundfinder",
        num_workers=16,
    )

    if len(localized_events) > 0:
        events_dict = {"localized_events": [e.to_dict() for e in localized_events]}
        with open(out_file, "w+") as f:
            json.dump(events_dict, f)

        print(f"saved {len(localized_events)} localized {sp} detections to {out_dir}")

        # filter by residual_rms and being between ground-level and
        # heights in meters relative to nearest recorder
        event_path = f"REDACTED_EVENTS_PATH/loca2024grid1_{sp}_localized_events.json"
        filtered_dir = "REDACTED_FILTERED_EVENTS_PATH"
        Path(filtered_dir).mkdir(exist_ok=True)

        max_height = 30
        min_height = -3

        def height_ok(e):
            distances = np.linalg.norm(
                e.receiver_locations - e.location_estimate, axis=1
            )
            nearest_recorder_z_position = e.receiver_locations[np.argmin(distances)][2]
            if (
                nearest_recorder_z_position + min_height
                < e.location_estimate[2]
                < nearest_recorder_z_position + max_height
            ):
                return True
            return False

        filtered = [l for l in localized_events if l.residual_rms < 1 and height_ok(l)]

        save_path = Path(filtered_dir) / Path(event_path).name.replace(
            "localized", "filtered"
        )
        events_dict = {"localized_events": [e.to_dict() for e in filtered]}
        with open(save_path, "w+") as f:
            json.dump(events_dict, f)

        len(localized_events), len(filtered)
    else:
        print(f"Zero events localized for {sp}")
    print(f"time elapsed: {(timer()-t0)/60} min")
print("finished all species")


# example of reloading the events:
# from loca_utils import from_dict
# with open('test_saving.json','r') as f:
#     reloaded_events = json.load(f)
# events = [from_dict(d) for d in reloaded_events['localized_events']]
