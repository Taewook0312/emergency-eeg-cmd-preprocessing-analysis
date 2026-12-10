# Quantitative EEG in Emergency Department Patients With Altered Consciousness

**Research repository:** *Incremental Prognostic Value of Automated Quantitative EEG in Emergency Department Patients With Altered Consciousness*  
**Manuscript status:** Submitted to *Epilepsia* (December 2026)

This repository is intended for the **automated EEG preprocessing and quantitative feature-analysis code** used in the ER consciousness study. The earlier CMD (command-following GO/NOGO) project is a different study and has been removed from the current repository files.

> **Code release status: pending.** The actual ER consciousness preprocessing and feature-extraction scripts have **not yet been supplied or uploaded**. The documentation below describes the submitted methods; it is not executable study code. Please do not cite this repository as a completed code release until those scripts have been reviewed and added.

## Study overview

The study included **4,141 emergency department encounters in 3,743 patients** who underwent routine EEG for altered consciousness. Automated EEG analysis produced **3,944 recording-level features** from 29 quantitative EEG measures, 17 spatial units and eight temporal summary statistics.

## EEG preprocessing described in the manuscript

1. Read Grass-Twin or Nicolet recordings, with 200 Hz acquisition and common-average reference.
2. Correct signal polarity and harmonize legacy 10–20 channel names.
3. Apply 1–99 Hz filtering and automated ICA-based EKG/EOG artifact correction.
4. Divide recordings into non-overlapping 10-second epochs and use AutoReject to repair or reject artifacts.
5. Retain up to 90 artifact-clean epochs from the end of the recording and apply 1–40 Hz filtering for feature extraction.

## Quantitative EEG feature analysis

The manuscript defines 29 measures in six families: amplitude/distribution, band power, spectral summary/ratios, complexity, connectivity, and graph measures. Features are calculated for 16 scalp electrodes and one whole-head summary, then aggregated across epochs using eight temporal statistics.

See [Preprocessing and Feature Methods](docs/preprocessing-and-features.md) for a detailed description derived from the submitted manuscript.

## Repository files

```text
README.md                           # Project overview and current release status
docs/
  preprocessing-and-features.md     # Methods from manuscript and supplement
  code-release-status.md            # Source-code availability checklist
.gitignore                          # Excludes clinical datasets and local outputs
```

**The original Python source files are still required** for this repository to serve as a reproducible code release. The clinical dataset is not intended to be made public.

## Availability and privacy

The clinical EEG and patient-level data cannot be published publicly. The manuscript states that de-identified supporting data may be shared by the corresponding authors on reasonable request, subject to institutional review board approval and a data transfer agreement.

The manuscript currently references this exact GitHub URL in its Data Availability statement. The repository remains private until the original ER consciousness source code has been uploaded, checked for sensitive information, and approved for public release.
