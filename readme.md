## Dataset_title

Creators: Sam Lapp (sam.lapp@colorado.edu)

Affiliations: University of Pittsburgh

Version number [v1]

DOI: tbd

### General characteristics
audio format: 10 second clips centered on variable-length localized events
dimensions localized: 3
number of localization arrays: 1
array geometry: triangular grid with ~30m spacing
sounds localized: songs of several Pennsylvania forest bird species
number of audio files: 6937
size: 3.1 Gb

Metadata Coordinate Reference System (CRS): grid-relative coordinates in meters, relative to the Western-most and Southern-most limits of the array:
EPSG:32617: 639715.4580515426 E, 4418672.600945205 N (UTM Zone 17S)

Audio clips were extracted with an offset for the calculated time of arrival per receiver. As a result, for well-localized events, the localized song will be temporally aligned in the clips, while the absolute real-world start time of each clip differs. 


## Study description

This study used an acoustic localization grid in Southwestern Pennsylvania to generate acoustically localized positions of forest birds with redundant measurements of each song at varying distances. The data was used to investigate singing volume and habitat attenuation in the context of acoustic distance estimation and quantifying the active space of songbird vocalizations in passive acoustic monitoring datasets. A manuscript describing these analyses is in review. 

This dataset provides 10-second audio clips centered on the 3-second window of each localized song for each microphone that participated in the acoustic localization of that song. The audio clips are accompanied by a table describing the positions, species, and timestamps of each localized song.

Personnel:
    Lapp, Sam (sam.lapp@colorado.edu). University of Pittsburgh. https://orcid.org/0000-0003-1637-6822
    Rhinehart, Tessa. University of Pittsburgh. https://orcid.org/0000-0002-4352-3464
    Knight, Elly. Boreal Avian Modelling Centre; Department of Biological Sciences at the University of Alberta. https://orcid.org/0000-0002-8578-892X
    Edwards, Brandon. Institute for Wetland and Waterfowl Research. https://orcid.org/0000-0003-0865-3076
    Yip, Dan. Environment and Climate Change Canada. https://orcid.org/0000-0002-7104-6482
    Bayne, Erin. Boreal Avian Modelling Centre; Department of Biological Sciences at the University of Alberta. https://orcid.org/0000-0002-0679-4521
    Kitzes, Justin. University of Pittsburgh. https://orcid.org/0000-0001-7839-3594

Data types collected: synchronized acoustic recordings, acoustically localized positions of bird songs, species ID of localized songs

Notes:
Anything else about the study site, for instance, if a particular species or behavior was observed that is relevant to the analysis
Describe anything noteworthy or unusual that should be considered during analysis of this data. 

### Species List
The following species were detected using the HawkEars regional classifier and localized using OpenSoundscape. We only retained songs during the review process, discarding localizations of calls or other sounds. The English common name is used for the `label` column in `localized_events.csv`. Species names follow the Avilist 2025 taxonomy. These data are also available in the `classes.csv` file. 

| Common Name | Localized Song Count | Scientific Name |
|---|---|---|
| Chestnut-sided Warbler | 151 | *Setophaga pensylvanica* |
| Common Yellowthroat | 151 | *Geothlypis trichas* |
| Hooded Warbler | 151 | *Setophaga citrina* |
| Eastern Towhee | 150 | *Pipilo erythrophthalmus* |
| Tennessee Warbler | 150 | *Leiothlypis peregrina* |
| Red-eyed Vireo | 150 | *Vireo olivaceus* |
| Ovenbird | 149 | *Seiurus aurocapilla* |
| American Redstart | 134 | *Setophaga ruticilla* |


## Files

`localized_events.csv`: table with a row describing each acoustically localized sound 

Columns:
event_id: unique identifier for each acoustically localized sound within the dataset
label: species localized (see `classes.csv` and description above)
start_timestamp: onset time of the event in ISO format (e.g., `2025-05-20T10:00:00.000-00:00`). Note that start timestamps are given in UTC, while the local timezone is Eastern Daylight Time (UTC-5).
duration: event length in seconds
x,y,z: estimated position of the sound source in meters; given relative to the Western-most microphone coordinate and Southern-most microphone coordinate
file_ids: list of `file_id` for audio clips that participated in the localization
    - maps to `file_id` column of `audio_file_table.csv`
file_start_time_offsets: time in seconds from start of each audio file listed in `file_ids`to the start of the event

`classes.csv`: table of species names and number of events per species.
Columns:
class: English common name, Avilist 2025 taxonomy; these values are used in `label` column of localized_events.csv
event_count: number of localized events in the dataset
scientific_name: Avilist 2025 scientific name
low_f: lower frequency of bandpass filter used prior to cross correlation during acoustic localization, in Hz
high_f: upper frequency of bandpass filter used prior to cross correlation during acoustic localization, in Hz


`/localization_metadata/audio_file_table.csv`: lists all audio files with a mapping to the microphone metadata (`point_table.csv`) using the `point_id` column. 
Columns:
- `file_id` a unique identifier for each audio file; maps to `file_ids` in localized_events.csv
- `relative_path`: path from the top level directory of this dataset to the audio clip; for example: `audio/clip_0000.wav`
- `point_id` identifies the microphone that recorded the audio clip; maps to `point_id` in point_table.csv
- start_timestamp: the start time of the audio clip in ISO format (e.g., `2025-05-20T10:00:00.000-00:00`). Note that start timestamps are given in UTC, while the local timezone is Eastern Daylight Time (UTC-5). 

`/localization_metadata/point_table.csv`: lists the positions of each microphone; `point_id` column maps to `point_id` in audio_file_table.csv. The coordinates (columns `x`, `y`, `z`)are given in meters, relative to the Western-most microphone coordinate and Southern-most microphone coordinate.

`clip_table.csv`: This table presents the localization metadata in alternative format, with one row per audio clip (rather than one row per localized event). Note that multiple rows correspond to a single localized event, as multiple microphones are used to perform a single acoustic localization. 
Columns:
event_id: unique identifier for each localized event (matches `event_id` in localized_events.csv)
file_id: the audio file associated with the event
start_time: the start time of the event in seconds relative to the start of the audio file
duration: the duration of the event in seconds
start_timestamp: the start time of the event in ISO format
distance_m: the distance from the microphone to the estimated sound source position, in meters
label: the common name of the species, matching the `label` column in localized_events.csv and described in `classes.csv`
event_position_x: estimated Easting position of the event in meters (grid-relative CRS)
event_position_y: estimated Northing position of the event in meters (grid-relative CRS)
event_position_z: estimated Elevation of the event in meters
receiver_position_x: measured Easting position of the microphone in meters (grid-relative CRS)
receiver_position_y: measured Northing position of the microphone in meters (grid-relative CRS)
receiver_position_z: measured Elevation of the microphone in meters
point_id: the unique identifier for each microphone (matches `point_id` in point_table.csv)
temp: temperature in celcius at time of recording

`/audio/`: Contains 10-second audio clips from each microphone for each localized event, temporally centered on the 3-second window where the event occurred

### Scripts
Scripts in this repository are included for reference, rather than to reproduce the exact localization parameters in the included tables. Running the scripts requires access to the large, unpublished passive acoustic monitoring dataset. The exception is that the review.ipynb notebook can be run on the included data from this repository to visualize temporal alignment of localized songs. 


`/scripts/1_sync_audio/sync_utils.py`: python script with functions to synchronize audio files 

`/scripts/1_sync_audio/sync_AudioMothGPS_dataset.py`: python script to accurately time-synchronize AudioMoth audio files by interpolating and resampling with GPS-recorded timestamps (runs on the raw, original PAM dataset, not included in this repository).

`/scripts/2_bird_classification/detect.py`: apply HawkEars species classification CNN to audio files to detect songs of target species across the full, original PAM dataset (not included in this repository). 

`/scripts/2_select_detections_to_localize`: python notebook to select detections from the automated species classifier to user for acoustic localization. Applies classifier score thresholding and selects commonly-detected classes for localization.

`/scripts/3_localize_detections/1_localize.py`: python notebook using OpenSoundscape to perform acoustic localization on selectred species detections.

`scripts/3_localize_detections/localization.py`: utilities for localization process

`scripts/4_review_localizations/review.ipynb`: notebook to visualize and review acoustically localized events; review process involves confirming that the detected sound was a song of the labeled species, and that cross correlation correctly captured the relative time of arrival of the song across microphones.

`/script/conda_env.yml`: conda enviornment file; to re-create Python environment used for these analyses, run `conda create -f python_environment.yml`

## Sites
State Game Lands 111, Pennsylvania, United States

The study plot is dominated by a dense understory featuring early-successional vegetation, and experienced selective harvest management 3 years prior to the data collection. Partial canopy cover is afforded by remaining mature trees, primarily oaks. The plot harbors a rich community of breeding songbirds, especially those that favor early successional habitats, with a high density of Chestnut-sided Warblers. 

## Hardware

Recorder source: Open Acoustic Devices
Recorder model: AudioMoth 1.2.0 with GPS receiver
Firmware version: AudioMoth GPS Firmware 1.0.8

## Recording properties

Date range of data: 2024-05-16 to 2024-05-16

Recording schedule description:
Times of recording: 06:00 to 11:00 local time (10:00 to 15:00 UTC)
Sleep-wake schedule: continuous recording
Sample rate: 32000 Hz
Other relevant settings: medium gain, 16-bit resolution, WAV format

Data aggregation notes:
We localized detections from 1 day of the deployment to avoid issues with the microphones falling from their deployed positions to the ground at an unknown date during the deployment. After acoustic localization, we randomly selected localized singing events for manual verification, then performed manual review until 150 (+/- 1) verified localizations were obtained for each species. In the case of American Redstart, we reviewed all localized events, which resulted in 134 verified localizations.


## Recorder positioning
Placement

Spatial pattern or geometry: 30-m spacing on an approximately triangular grid, with a total of 92 microphones. 

Spacing: approximately 30m spacing between adjacent microphones

Dimensions of array: approximately 220 by 220 m

Deployment:
Describe any particular decisions relevant to the deployment, for instance:
General info/size of what the recorders were deployed on (E.g. top of 3m poles, on trees between 10-20cm DBH)
Particular protective housing or hardware used to affix recorders to trees/poles
Special deployment instructions, e.g. if devices were deployed facing north, 
If recorders were deployed sequentially at the same points multiple times, or batteries/SD cards in the recorders were refreshed, explain the sequence here. 

## Position measurement
We measured microphone positions with a pair of Emlid RS2 RTK GPS units in base-rover mode, which achieved 20 mm estimated accuracy. However, we observed that the measured positions would drift up to 5 meters over time. 


## Synchronization

Synchronization type: GPS onboard Audiomoth

Synchronization frequency: GPS timestamps taken every 1 second 

Synchronization method: resampling for interpolation to the nominal sampling rate, using GPS timestamps recorded every 1 second. 

Recording start/end time trimming: Synchronized recordings taken simultaneously were not trimmed to the same start/end time, but instead kept at their original durations. 

Scripts: `scripts/1_sync_audio/sync_AudioMothGPS_dataset.py` and `scripts/1_sync_audio/sync_utils.py`

## Sound detection:

We used the HawkEars regional species classifier to detect songs of forest songbirds in Pennsylvania (`see scripts/2_bird_classification/detect.py`). Audio was not denoised or otherwise pre-processed. We detected and localized songs from several bird species that breed in Pennsylvania forest habitats (listed in classes.csv). 

Detection strategy: HawkEars species classification CNN

Detector name and version: HawkEars v1.0.8 [1]

Link to detector information: https://github.com/jhuus/HawkEars

Post-processing detector outputs: 
We used a universal score threshold of -1 (logit score) for species detections, and excluded several non-local species from the HawkEars detections. We then examined species detection rates to select the species included in this dataset. We did not manually verify species detections before localization, as we later perform manual review of localized events. 

Scripts/resources: 
`scripts/2_bird_classification/2_select_detections_to_localize.ipynb`

## Localization:
Time-delay-of-arrival based acoustic localization was performed in OpenSoundscape v0.12.1. 

Localization algorithm: 
- tdoa optimization with SoundFinder

Time delay calculation:
- Cross correlation algorithm: GCC-PHAT
- Filter: bandpass filter is applied prior to cross correlation, using species specific frequency ranges listed in `classes.csv`


Error rejection parameters: 
- Minimum number of microphones with detection to attempt localization: 5
- Maximum distance from one receiver to adjacent receivers when grouping detections: 40
- Cross correlation threshold: 0.02 (if the maximum cross correlation value is below this threshold, the microphone's audio is not used in the event's localization)

Post-localization filtering: 
- Positions with the root-mean-square residual of time delay (in meters) greater than 1 meter were removed. 
- Positions whose height estimates were below -3 m or above 30 m were removed.

Scripts: `scripts/3_localize_detections/1_localize.py` and `scripts/3_localize_detections/localization.py`

### Manual review:

We manually reviewed temporally aligned audio segments from each acoustic localization event to confirm that (1) cross correlation aligned the sound of interest rather than another sound; (2) the detected sound was a song of the labeled species (calls were rejected); and (3) to select the temporal portion of the localized audio clip at which the focal species song was louder than any other sounds in the soundscape. Audio files were removed from the localized event if other sounds were of equal or louder volume compared to the target sound, within the frequency range of the target sound. The selected time window is the window for which remaining clips had the target species song as the loudest sound in the species' frequency range. 

Scripts/resources: `scripts/4_review_localizations/review.ipynb`

## Observational data
None included in this dataset. Contact the authors for observed bird positions from the same localization grid; note that the singing events from the observed birds were not necessarily the same events that were randomly selected for review and inclusion in this dataset.  

## Acknowledgements
We thank Chapin Czarnecki, Hannah Nossan, and Maya Lapp for assistance with field data collection. This work was supported financially by NSF and the Gorgon and Betty Moore Foundation. We thank the Pittsburgh Supercomputing Center and the Center for Research Computing at the University of Pittsburgh for resources provided.


## License
Creative Commons license - Attribution - CC BY 4.0. See LICENSE.txt for details.

## References:
[1] Huus, Jan, et al. "HawkEars: A regional, high-performance avian acoustic classifier." Ecological Informatics 87 (2025): 103122.