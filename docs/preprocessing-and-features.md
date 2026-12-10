# EEG Preprocessing and Quantitative Feature Extraction

This document summarizes the **submitted ER consciousness manuscript** and Supplementary Methods S2. It does **not** represent a verified implementation or claim that the original scripts have been released.

## EEG preprocessing

| Step | Submitted study specification |
| --- | --- |
| EEG systems | Grass-Twin and Nicolet; 200 Hz; common-average reference |
| Signal polarity | Invert signal sign to correct the system export convention |
| Channel names | T3→T7, T4→T8, T5→P7 and T6→P8 |
| First band-pass | 1–99 Hz, before component analysis |
| Artifact correction | Automated ICA with 15 components; EKG- and EOG-correlated components removed without manual selection |
| Montage and channel set | MNE `standard_1020`; 16 standard scalp electrodes for analysis, excluding T1/T2 and non-scalp channels |
| Epoching | Consecutive, non-overlapping 10-second epochs |
| Epoch QC | AutoReject fitted separately for each recording, with rejection or repair of contaminated data |
| Feature band-pass | 1–40 Hz after artifact-clean epoch selection |
| Temporal selection | Up to 90 artifact-clean epochs (up to 900 seconds), selected from the end of the recording; they need not be contiguous |

These are distinct from the **CMD study's 2-second GO/NOGO epochs** and must not be confused with that earlier project.

## Quantitative EEG feature families

The submitted study specified **29 features** across the following six groups:

| Feature family | Count | Features |
| --- | ---: | --- |
| Amplitude and distribution | 5 | Mean, standard deviation, skewness, kurtosis, root mean square |
| Band power | 6 | Welch-based delta (1–4 Hz), theta (4–8 Hz), alpha (8–13 Hz), beta (13–30 Hz), gamma (30–40 Hz), sigma (12–15 Hz) |
| Spectral summary and ratios | 7 | Peak alpha frequency, alpha/delta ratio, theta/alpha ratio, median frequency, 95% spectral edge, spectral centroid, normalized spectral entropy |
| Complexity | 4 | Sample entropy, three-scale multiscale entropy, normalized median-binarized Lempel–Ziv complexity, Higuchi fractal dimension |
| Connectivity | 4 | Alpha-band coherence, imaginary coherence, Pearson correlation and mutual information |
| Graph | 3 | Weighted clustering coefficient, weighted degree, node local efficiency |

The manuscript describes Welch spectra with a **256-sample FFT for band power** and a **512-sample Welch spectrum for spectral summaries**, and connectivity/graph features based on the alpha band.

## Spatiotemporal aggregation

- 29 measurements × 17 spatial units (16 electrodes and whole-head mean) = **493 epoch-level measurements**.
- Eight across-epoch summaries: mean, standard deviation, minimum, maximum, median, linear trend over epoch index, mean absolute successive difference, and second-half minus first-half mean.
- 493 × 8 = **3,944 recording-level features**.

The exact implementation, edge handling, dependency versions and numerical output must be verified against the original analysis scripts before the code is publicly released.

## Scope of the requested code release

This repository is being prepared specifically for **EEG preprocessing and quantitative EEG feature extraction**. Modeling, ablation experiments and table/figure generation are not represented as implemented or released here. If the manuscript's Data Availability statement retains a broader commitment, that scope should be reconciled with the corresponding authors before publication.
