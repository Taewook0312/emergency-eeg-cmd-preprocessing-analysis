# Emergency EEG CMD: Preprocessing and Analysis Methods

This document describes the research workflow implemented in the [CMD EEG Preprocessing and Analysis Notebook](../notebooks/cmd_eeg_preprocessing_analysis.ipynb). It documents the existing code; it does not introduce new analyses or recalculate results.

## 1. Event Synchronization

- To handle potential EDF annotation encoding issues, the code attempts to read the file using UTF-8, CP949, EUC-KR, and Latin-1, in that order.
- Natus recordings use S/E markers from EDF annotations. TWin recordings use separately recorded acquisition start and S/E times as timing references.
- The previously prepared CMD annotation spreadsheet is aligned with the EEG recording, GO/NOGO events are added, and event durations and recording boundaries are checked.

## 2. EEG Preprocessing and Artifact Handling

- Channel names, including the legacy T3/T4/T5/T6 labels, are standardized to up to **19 channels** of the international 10–20 system.
- A **1–30 Hz band-pass filter** is applied to the EEG signal.
- Up to **15 ICA components** are used to handle ECG/EOG-related artifacts.
- Each approximately **10-second CMD period** is divided into **five 2-second epochs**.
- `autoreject` is used to assess bad epochs and summarize usable epochs, trials, conditions, and GO/NOGO pairs. The QC criteria included in the code are exploratory study-specific criteria, not universally established thresholds for the entire patient population.

## 3. CMD GO/NOGO Feature Extraction and Analysis

- Current source density (CSD; Surface Laplacian) and multitaper power spectral density (PSD) are computed.
- Power features are extracted from the frequency bands defined in the code: **Delta (1–3 Hz), Theta (4–7 Hz), Alpha (8–13 Hz), and Beta (14–30 Hz)**.
- A linear SVM with **Leave-One-Group-Out** validation based on hand/trial pairs is used to discriminate GO from NOGO and calculate AUC.
- An empirical p-value is estimated using **1,000 permutations**. Both the original AUC and direction-independent AUC are reported, as implemented in the code.
- Additional features include Higuchi fractal dimension, Lempel–Ziv complexity, permutation entropy, and phase-amplitude coupling (PAC).
- For PAC analysis, only 10-second intervals with all five constituent 2-second epochs considered valid are included.
- Paired GO/NOGO measurements are compared using the Wilcoxon signed-rank test and paired t-test, with Benjamini–Hochberg false discovery rate (FDR) correction applied to the relevant tests.

## 4. Output Files

The analysis code saves preprocessing QC summaries, an intermediate FIF file, GO/NOGO feature and AUC tables, and a multi-sheet Excel workbook containing statistical summaries to local storage. Patient-level result files are not included in this repository.

## 5. Implementation and Validation Scope

The workflow is distributed as a single notebook to preserve the original analysis procedures and execution order. The code was used by the researchers with clinical data. During preparation of the GitHub documentation, the full analysis was not rerun on patient data. Static source-code checks should not be interpreted as validation of the research findings.
