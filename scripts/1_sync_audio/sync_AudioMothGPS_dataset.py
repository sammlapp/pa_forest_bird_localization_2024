"""sync all audio from an entire dataset by using the PPS data to generate audio
files starting at a known time and having the exact desired sampling rate

This script is provided for reference only, as the original dataset it was run
on is not included in the public repository.
"""

from sync_utils import correct_sample_rate, process_pps_file, trim_to_start_on_minute
from pathlib import Path
from tqdm import tqdm
from opensoundscape import Audio
import pandas as pd
import concurrent.futures

# if True, if output file exists, skips
# set to False to overwrite outputs
skip_if_completed = True
audio_root = Path("REDACTED_AUDIO_PATH")
output_folder = Path("REDACTED_SYNCED_AUDIO_PATH")


def sync_entire_sd(sd_folder):
    audio_files = list(sd_folder.glob("*.WAV"))
    success_record = []

    # make the directory for each sd card in the output folder
    out_sd = output_folder / sd_folder.stem
    out_sd.mkdir(exist_ok=True, parents=True)
    print(f"There are {len(audio_files)} files in {sd_folder}")

    for file in audio_files:
        # check if already completed
        out_filename = out_sd / file.name
        if out_filename.exists() and skip_if_completed:
            success_record.append(True)
            continue
        try:
            # Get the processed PPS DF
            pps_file = file.parent / str(file.stem + ".CSV")
            assert pps_file.exists()
            processed_pps_df = process_pps_file(pps_file)

            # Resample the audio
            resampled_audio = correct_sample_rate(
                Audio.from_file(file), processed_pps_df, desired_sr=output_sr
            )

            # if recording starts with seconds!=0 in timestamp, trim to start at next even minute
            # this ensures the clips will align for 3s or 5s prediction windows
            resampled_audio = trim_to_start_on_minute(resampled_audio)

            # save
            processed_pps_df.to_csv(out_sd / file.with_suffix(".csv").name)
            resampled_audio.save(out_filename)
            success_record.append(True)
        except Exception as exc:
            # raise
            print(f"Exception was raised while attempting to resample/sync {file}:")
            print(exc)
            success_record.append(False)

    return pd.DataFrame(
        zip(audio_files, success_record), columns=["audio_file", "success"]
    )


card_IDs = list(audio_root.glob("MSD*"))

output_sr = 24000

with concurrent.futures.ProcessPoolExecutor(max_workers=4) as executor:  #
    sd_folders = tqdm(card_IDs)
    all_success_records = list(executor.map(sync_entire_sd, sd_folders))

    pd.concat(all_success_records).to_csv(
        output_folder / Path("sync_success_fail_record.csv")
    )
