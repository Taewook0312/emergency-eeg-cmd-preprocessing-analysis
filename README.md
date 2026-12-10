# Emergency Department Altered Consciousness — EEG Preprocessing

Code repository accompanying the research project **“Incremental Prognostic Value of Automated Quantitative EEG in Emergency Department Patients With Altered Consciousness”** (submitted to *Epilepsia*).

## Scope

This release contains the **EEG preprocessing workflow up to AutoReject** extracted from the previously supplied research notebook. The code covers EDF loading, electrode/channel standardization, filtering, ICA-based ECG/EOG artifact handling, fixed-length epoching, and automated epoch quality control.

**The original 1–30 Hz band-pass filter is preserved without modification.** The previous task-specific annotation and analysis pipeline was removed, and its event-dependent epoching was replaced with non-overlapping **10-second epochs** to allow AutoReject to run without task event annotations.

This is a **preprocessing-only implementation**, not the complete study analysis pipeline. No quantitative feature extraction, temporal feature summaries, model training, ablation studies, or table/figure generation scripts are included. This adapted preprocessing code has not been re-executed on the clinical recordings during repository preparation.

> **Methods consistency:** The submitted manuscript describes a 1–99 Hz initial filter and a 1–40 Hz feature-extraction filter. This repository intentionally preserves the original uploaded code's **1–30 Hz filter** as requested; therefore the current preprocessing script is **not asserted to be an exact reproduction of the manuscript preprocessing methods**. Please reconcile this difference before describing the repository as the final paper implementation.

## Files

```text
notebooks/
  er_consciousness_preprocessing.ipynb  # Source-derived notebook through AutoReject
scripts/
  er_consciousness_preprocessing.py     # Corresponding Python script
  validate_notebook.py                 # Static checks (no clinical data needed)
docs/
  preprocessing.md                     # Processing steps and scope
requirements.txt                       # Required libraries
.gitignore                             # Excludes clinical data and local outputs
```

## Processing stages

1. Load an EDF with UTF-8/CP949/EUC-KR/Latin-1 encoding fallback.
2. Normalize channel labels and use the MNE `standard_1020` montage, retaining the 19-channel preprocessing candidate list from the original source.
3. Apply the **unchanged 1–30 Hz EEG band-pass filter**.
4. Detect ECG/EOG channels and run ICA with up to 15 components (`random_state=97`), automatically excluding identified artifact components.
5. Divide the recording into consecutive non-overlapping 10-second epochs (without task events).
6. Apply `autoreject.AutoReject` (`n_jobs=1`, `random_state=42`) and summarize usable/rejected epochs.

## Installation

```bash
python -m pip install -r requirements.txt
```

## Run (Python)

```bash
export EEG_EDF_PATH=/path/to/authorized/recording.edf
export EEG_CHANNEL_FORMAT=nicolet
python scripts/er_consciousness_preprocessing.py
```

On Windows PowerShell:

```powershell
$env:EEG_EDF_PATH="D:\authorized_data\recording.edf"
$env:EEG_CHANNEL_FORMAT="nicolet"
python scripts/er_consciousness_preprocessing.py
```

Set `EEG_CHANNEL_FORMAT` to `nicolet` or `natus` for the applicable channel-name normalization branch. The default is `nicolet`. You can also run the [notebook](notebooks/er_consciousness_preprocessing.ipynb) one cell at a time.

To save processed epochs and QC tables locally, set `EEG_SAVE_OUTPUTS=1` and optionally `EEG_OUTPUT_DIR` (default: `results`). Generated files are excluded by `.gitignore`. No EDF or clinical data are required for the static source check:

```bash
python scripts/validate_notebook.py
```

## Data and publication notes

No clinical EDF recordings, personal identifiers, outcome tables, or patient-level feature data are included. The submitted manuscript's Data Availability section references this repository and mentions a broader code release; those availability statements should be reconciled with the **preprocessing-only** contents of this release.

**Repository visibility should remain private until the preprocessing adaptation, the manuscript-method difference, and the project owner's publication approval have been checked.**
