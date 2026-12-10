# ER Consciousness Code Release Status

**Current repository status: documentation only — source-code upload pending.**

The earlier CMD (command-following GO/NOGO) notebook and its experiment-specific utilities have been removed from the current main-branch file tree. They are not a substitute for the ER consciousness study's implementation.

The following existing, study-validated source files must be supplied and reviewed before this repository can truthfully be described as a completed code release:

- [ ] EDF loading, polarity correction, channel harmonization, first-stage filtering and automated ICA
- [ ] AutoReject, 10-second epoching, clean-epoch selection and second-stage filtering
- [ ] The 29 EEG feature calculations and 17 spatial-unit summaries
- [ ] Eight temporal summaries and generation of the 3,944 recording-level features
- [ ] Required package versions, execution instructions and authorized input schema
- [ ] Removal of patient identifiers, internal paths, credentials and protected output data
- [ ] Review of Git history and final approval to switch repository visibility to public

The manuscript's Data Availability statement cites this repository. The repository should remain **private** until the actual research scripts are published; methods documentation alone does not satisfy the stated availability of analysis code.

**Note:** Removing CMD files from the latest commit does not by itself erase them from older Git commits. History must be reviewed or appropriately replaced before public release.
