# Input Requirements and Data Privacy

The notebook in this repository uses clinical EDF files that the researcher is authorized to access, together with previously prepared CMD event annotation spreadsheets. **The repository contains code and documentation only; it does not include raw EEG recordings or patient-level results.**

## Environment Variables

| Environment Variable | Description |
| --- | --- |
| `EEG_EDF_PATH` | Path to a local EDF recording |
| `EEG_ANNOTATION_PATH` | Path to a CMD event annotation `.xlsx` file |
| `EEG_OUTPUT_DIR` | Directory for analysis results (default: `results`) |
| `EEG_ANNOTATION_MODE` | `natus`: use EDF S/E markers; `twin`: use separately recorded timing information |
| `EEG_CHANNEL_FORMAT` | `nicolet` or `natus` channel-name handling |
| `TWIN_RECORDING_START` | TWin recording start time (`HH:MM:SS.ss`) |
| `TWIN_S_TIME` | TWin S marker time (`HH:MM:SS.ss`) |
| `TWIN_E_TIME` | TWin E marker time (`HH:MM:SS.ss`) |

## Annotation Spreadsheet

Event timing alignment and annotation preparation must be completed before the spreadsheet is supplied to the notebook. Referenced columns include `Name`, `Name_clean`, `mark_clean`, `row_type`, `record_in_rel_sec`, `event_start_sec`, `event_end_sec`, `cmd_annotation`, `hand`, `condition`, `go_nogo`, and `trial_num`.

CMD event labels follow conventions such as `CMD_R_GO_T01` and `CMD_R_NOGO_T01`. The upstream process that converts raw event records into this annotation spreadsheet is not included in the currently uploaded notebook.

## Data Sharing and Privacy Precautions

- Do not upload raw EDF recordings, patient information, individual annotation files, or patient-level results to GitHub.
- Do not include account credentials, internal network paths, personal computer absolute paths, or other sensitive information in code or execution outputs.
- Before changing repository visibility, review both the current files and the Git commit history.
- Decisions regarding data sharing and software licensing must follow institutional requirements and approval by the principal investigator.
