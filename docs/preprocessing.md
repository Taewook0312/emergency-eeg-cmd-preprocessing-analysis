# Preprocessing Workflow

This notebook and its corresponding Python script retain the preprocessing sequence from the previously uploaded research code while removing task-specific analysis.

## Implementation

| Stage | Implemented behavior |
| --- | --- |
| EDF loading | `mne.io.read_raw_edf` with encoding fallback; local recording path from `EEG_EDF_PATH` |
| Channel names | Normalize legacy T3/T4/T5/T6 names and available 10–20 channels; map ECG/EOG channels |
| Montage | MNE `standard_1020` |
| Band-pass filter | **1–30 Hz** on EEG channels (**unchanged** from the earlier notebook) |
| ICA | Up to 15 components; `random_state=97`; automated detection of ECG/EOG components |
| Epochs | Continuous EEG split into non-overlapping **10-second** epochs without task event annotations |
| AutoReject | `AutoReject(n_jobs=1, random_state=42)`; bad epoch rejection / channel interpolation and basic QC summaries |

The original preprocessing was followed by task-annotation-based epoching and task-specific statistical analyses. Those sections were excluded from this release. Because an epoch input is needed for AutoReject, a 10-second, continuous-recording epoch stage replaces the original task-event epoch construction.

**Important:** This is a source-derived adaptation, not a separately validated reproduction of the full processing pipeline in the submitted paper. In particular, the retained 1–30 Hz filter differs from the manuscript's reported 1–99 Hz initial filtering and 1–40 Hz feature-filtering stages. The notebook includes no quantitative EEG feature extraction or temporal feature aggregation.

The fixed-length epochs respect annotations whose descriptions are prefixed with `BAD` when `reject_by_annotation=True`. Artefact correction relies on the ECG/EOG channels available in the input EDF. Review montage completeness, channel types, ICA output and AutoReject QC in the clinical environment before release.

## Outputs

By default the code creates no persistent data files. When `EEG_SAVE_OUTPUTS=1`, it writes `clean_eeg-epo.fif`, `epoch_qc.csv` and `qc_summary.csv` under `EEG_OUTPUT_DIR` (default: `results`). These are private local outputs and are ignored by Git.
