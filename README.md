# Emergency EEG CMD: Preprocessing and Analysis

This repository contains Python research code for analyzing **CMD (command-following) GO/NOGO responses** in EEG recordings from emergency department patients. It documents the preprocessing, quality control (QC), feature extraction, and statistical analysis procedures implemented in the Jupyter Notebook used for the study.

## Repository Structure

```text
notebooks/
  cmd_eeg_preprocessing_analysis.ipynb  # Integrated preprocessing and analysis
docs/
  analysis-methods.md                   # Analysis methodology
  input-and-privacy.md                  # Input requirements and data privacy
scripts/
  validate_notebook.py                  # Source validation without clinical data
.github/workflows/
  notebook-check.yml                   # Automated GitHub checks
requirements.txt                       # Python dependencies
.gitignore                             # Files excluded from version control
```

**Main analysis code:** [CMD EEG Preprocessing and Analysis Notebook](notebooks/cmd_eeg_preprocessing_analysis.ipynb)

## Analysis Workflow

1. **EDF and event synchronization:** Synchronize the EDF recording with a previously prepared CMD annotation spreadsheet, including S/E markers and GO/NOGO events. The code supports `natus` and `twin` input modes.
2. **EEG preprocessing:** Standardize channel labels according to the 10–20 system (up to 19 channels), apply the montage and a 1–30 Hz filter, perform ICA-based artifact handling, and divide each 10-second CMD period into five 2-second epochs.
3. **Quality control (QC):** Use `autoreject` to assess bad epochs and identify valid trials and GO/NOGO pairs.
4. **Feature extraction and analysis:** Compute CSD/Surface Laplacian, multitaper PSD, band power, SVM-based GO/NOGO AUC, permutation tests, Higuchi fractal dimension (FD), Lempel–Ziv complexity (LZC), permutation entropy, phase-amplitude coupling (PAC), and paired statistical comparisons.
5. **Output:** Save QC summaries and analysis results to the local `results/` directory.

For additional details, see [Analysis Methods](docs/analysis-methods.md).

## Installation and Usage

Install the required Python packages and launch JupyterLab:

```bash
python -m pip install -r requirements.txt
jupyter lab
```

Use local data paths that are authorized for your research environment.

**Windows PowerShell example**

```powershell
$env:EEG_EDF_PATH="D:\your_private_data\recording.edf"
$env:EEG_ANNOTATION_PATH="D:\your_private_data\cmd_annotations.xlsx"
$env:EEG_OUTPUT_DIR="results"
$env:EEG_ANNOTATION_MODE="natus"
$env:EEG_CHANNEL_FORMAT="nicolet"
```

**macOS/Linux example**

```bash
export EEG_EDF_PATH=/path/to/authorized/recording.edf
export EEG_ANNOTATION_PATH=/path/to/authorized/cmd_annotations.xlsx
export EEG_OUTPUT_DIR=results
export EEG_ANNOTATION_MODE=natus
export EEG_CHANNEL_FORMAT=nicolet
```

- `EEG_ANNOTATION_MODE=natus`: Use S/E annotations embedded in the EDF recording.
- `EEG_ANNOTATION_MODE=twin`: Use separately recorded acquisition start and S/E times. Set `TWIN_RECORDING_START`, `TWIN_S_TIME`, and `TWIN_E_TIME` in `HH:MM:SS.ss` format.
- `EEG_CHANNEL_FORMAT=nicolet` or `natus`: Select the channel-name standardization procedure for the recording system.

Open the [Notebook](notebooks/cmd_eeg_preprocessing_analysis.ipynb) and execute its cells sequentially. The input annotation file must be an `.xlsx` spreadsheet with event timing and annotations already prepared and aligned. The preceding procedure used to generate this spreadsheet is not included in the current notebook. See [Input Requirements and Data Privacy](docs/input-and-privacy.md) for the relevant input fields and precautions.

## Code and Reproducibility Notes

- The original sequence of calculations and dependencies between notebook variables has been retained to preserve the research workflow.
- Prior execution outputs, personal computer paths, and patient-specific input information were removed when preparing the GitHub version.
- The complete workflow was not rerun on patient data during this documentation update.
- Since exact dependency versions were not specified in the original source, `requirements.txt` lists package names without pinned versions. The validated Python and package versions should be documented when preparing a reproducible publication release.

**Data-independent source validation**

```bash
python scripts/validate_notebook.py
```

GitHub Actions checks Python syntax and notebook structure automatically. These checks do not constitute numerical validation of the clinical analysis results.

## Data Availability and Privacy

Patient EDF recordings, identifiable patient information, annotation spreadsheets, and patient-level feature or result tables are not included in this repository. The repository is currently private. Any public release, licensing, or citation information should be determined in accordance with the principal investigator's approval and institutional policies.
