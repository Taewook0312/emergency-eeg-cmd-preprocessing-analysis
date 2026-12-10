"""Source-derived ER EEG preprocessing through AutoReject only.

Filtering from the original notebook (1–30 Hz) is intentionally unchanged.
The 10-second epoching stage replaces task-event-dependent epochs.
"""

import os
from pathlib import Path

import mne
import numpy as np
import pandas as pd
from mne.preprocessing import ICA
from autoreject import AutoReject

edf_path = Path(os.environ.get("EEG_EDF_PATH", "data/recording.edf"))
output_folder = Path(os.environ.get("EEG_OUTPUT_DIR", "results"))
CHANNEL_FORMAT = os.environ.get("EEG_CHANNEL_FORMAT", "nicolet").lower().strip()
if CHANNEL_FORMAT not in {"nicolet", "natus"}:
    raise ValueError("EEG_CHANNEL_FORMAT must be 'nicolet' or 'natus'")
if not edf_path.is_file():
    raise FileNotFoundError(f"EEG file not found: {edf_path}")

def read_raw_edf_safe(edf_path, preload=True, verbose=True):
    last_error = None
    for enc in ("utf-8", "cp949", "euc-kr", "latin1"):
        try:
            raw = mne.io.read_raw_edf(str(edf_path), preload=preload, encoding=enc, verbose=verbose)
            return raw, enc
        except Exception as exc:
            last_error = exc
    raise RuntimeError("Could not read EDF with supported encodings") from last_error

raw, used_encoding = read_raw_edf_safe(edf_path, preload=True, verbose=True)
print(f"Loaded EDF using {used_encoding}; {raw.info['sfreq']} Hz; {len(raw.ch_names)} channels")


if CHANNEL_FORMAT == 'nicolet':
    import mne
    import re

    # 논문/GitHub 기준 19개 channel
    paper_channels = [
        "C3", "C4", "O1", "O2", "Cz",
        "F3", "F4", "F7", "F8", "Fz",
        "Fp1", "Fp2", "P3", "P4", "Pz",
        "T7", "T8", "P7", "P8"
    ]

    # 구형 명칭을 modern 10-20 명칭으로 변환
    legacy_map = {
        "T3": "T7",
        "T4": "T8",
        "T5": "P7",
        "T6": "P8",
    }

    # 대소문자 표준화
    canonical_map = {
        "FP1": "Fp1",
        "FP2": "Fp2",
        "FZ": "Fz",
        "CZ": "Cz",
        "PZ": "Pz",
        "C3": "C3",
        "C4": "C4",
        "O1": "O1",
        "O2": "O2",
        "F3": "F3",
        "F4": "F4",
        "F7": "F7",
        "F8": "F8",
        "P3": "P3",
        "P4": "P4",
        "T3": "T7",
        "T4": "T8",
        "T5": "P7",
        "T6": "P8",
        "T7": "T7",
        "T8": "T8",
        "P7": "P7",
        "P8": "P8",
    }


    def clean_eeg_name(ch):
        """
        Nicolet / TWin / 일반 EDF 채널명을 논문 기준 10-20 이름으로 정리.
        
        예:
        EEG Fp1-AV  -> Fp1
        EEG C3-AV   -> C3
        EEG Fz-AV   -> Fz
        EEG T3-AV   -> T7
        EEG T5-AV   -> P7
        """
        ch2 = str(ch).strip()

        # 앞쪽 EEG prefix 제거
        ch2 = re.sub(r"^EEG\s+", "", ch2, flags=re.IGNORECASE)

        # 공백 정리
        ch2 = ch2.strip()

        # reference suffix 제거
        # -AV, -AVG, -REF, -Ref, -LE, -A1, -A2 등
        ch2 = re.sub(r"-(AV|AVG|REF|LE|A1|A2|M1|M2)$", "", ch2, flags=re.IGNORECASE)

        # 다시 공백 정리
        ch2 = ch2.strip()

        # 대소문자 표준화 및 legacy 변환
        key = ch2.upper()
        ch2 = canonical_map.get(key, ch2)

        # 혹시 남아있는 legacy 재확인
        ch2 = legacy_map.get(ch2, ch2)

        return ch2


    def prepare_paper_channels_and_montage(raw):
        raw2 = raw.copy()

        print("===== Original channel names =====")
        for ch in raw2.ch_names:
            print(ch, "->", clean_eeg_name(ch))

        rename_dict = {}

        for ch in raw2.ch_names:
            u = ch.upper()

            # ECG/EOG/Photic 등은 paper channel rename 대상 아님
            if any(k in u for k in ["ECG", "EKG", "EOG", "PHOTIC"]):
                continue

            target = clean_eeg_name(ch)

            # paper channel 후보만 rename
            if target in paper_channels and target != ch:
                if target not in raw2.ch_names and target not in rename_dict.values():
                    rename_dict[ch] = target
                else:
                    print(f"[주의] rename 중복 가능성으로 건너뜀: {ch} -> {target}")

        if rename_dict:
            print("\nRename 적용:")
            print(rename_dict)
            raw2.rename_channels(rename_dict)
        else:
            print("\n적용할 rename 없음")

        # 채널 타입 정리
        ch_type_map = {}

        for ch in raw2.ch_names:
            u = ch.upper()

            if any(k in u for k in ["ECG", "EKG"]):
                ch_type_map[ch] = "ecg"

            elif any(k in u for k in ["EOG", "HEOG", "VEOG", "UEOG", "DEOG", "RE-LE"]):
                ch_type_map[ch] = "eog"

            elif "PHOTIC" in u:
                ch_type_map[ch] = "stim"

            # 논문 19채널에도 안 들어가고, montage에도 중요하지 않은 T1/T2는 misc 처리
            elif clean_eeg_name(ch) in ["T1", "T2"]:
                ch_type_map[ch] = "misc"

        if ch_type_map:
            raw2.set_channel_types(ch_type_map, on_unit_change="ignore")
            print("\nChannel type 설정:")
            print(ch_type_map)

        # montage 설정
        montage = mne.channels.make_standard_montage("standard_1020")
        raw2.set_montage(montage, on_missing="warn")

        available = [ch for ch in paper_channels if ch in raw2.ch_names]
        missing = [ch for ch in paper_channels if ch not in raw2.ch_names]

        print("\n===== Paper channel check =====")
        print("사용 가능한 paper channels:", available)
        print("없는 paper channels:", missing)
        print("사용 채널 수:", len(available), "/ 19")

        return raw2, available, missing


    raw_std, available_paper_channels, missing_paper_channels = prepare_paper_channels_and_montage(raw)

if CHANNEL_FORMAT == 'natus':
    # 논문/GitHub 기준 19개 channel
    paper_channels = [
        "C3", "C4", "O1", "O2", "Cz",
        "F3", "F4", "F7", "F8", "Fz",
        "Fp1", "Fp2", "P3", "P4", "Pz",
        "T7", "T8", "P7", "P8"
    ]

    # 구형 명칭을 modern 10-20 명칭으로 변환
    legacy_map = {
        "T3": "T7",
        "T4": "T8",
        "T5": "P7",
        "T6": "P8"
    }

    def clean_eeg_name(ch):
        ch2 = str(ch).strip()
        ch2 = ch2.replace("EEG ", "")
        ch2 = ch2.replace("-Ref", "")
        ch2 = ch2.replace("-REF", "")
        ch2 = ch2.replace("-Avg", "")
        ch2 = ch2.replace("-AVG", "")
        ch2 = ch2.strip()
        ch2 = legacy_map.get(ch2, ch2)
        return ch2

    def prepare_paper_channels_and_montage(raw):
        raw2 = raw.copy()
        
        rename_dict = {}
        used_targets = set(raw2.ch_names)
        
        for ch in raw2.ch_names:
            u = ch.upper()
            
            # ECG/EOG는 이름 변경하지 않음
            if any(k in u for k in ["ECG", "EKG", "EOG"]):
                continue
            
            target = clean_eeg_name(ch)
            
            # paper channel 후보만 표준명으로 rename
            if target in paper_channels and target != ch:
                if target not in raw2.ch_names and target not in rename_dict.values():
                    rename_dict[ch] = target
                else:
                    print(f"[주의] rename 중복 가능성으로 건너뜀: {ch} -> {target}")
        
        if rename_dict:
            print("Rename 적용:")
            print(rename_dict)
            raw2.rename_channels(rename_dict)
        
        # ECG/EOG 채널 타입 정리
        ch_type_map = {}
        for ch in raw2.ch_names:
            u = ch.upper()
            if any(k in u for k in ["ECG", "EKG"]):
                ch_type_map[ch] = "ecg"
            elif any(k in u for k in ["EOG", "HEOG", "VEOG", "RE-LE", "UEOG", "DEOG"]):
                ch_type_map[ch] = "eog"
        
        if ch_type_map:
            raw2.set_channel_types(ch_type_map, on_unit_change="ignore")
            print("ECG/EOG channel type 설정:")
            print(ch_type_map)
        
        # montage 설정
        montage = mne.channels.make_standard_montage("standard_1020")
        raw2.set_montage(montage, on_missing="warn")
        
        available = [ch for ch in paper_channels if ch in raw2.ch_names]
        missing = [ch for ch in paper_channels if ch not in raw2.ch_names]
        
        print("\n사용 가능한 paper channels:", available)
        print("없는 paper channels:", missing)
        print("사용 채널 수:", len(available), "/ 19")
        
        return raw2, available, missing


    raw_std, available_paper_channels, missing_paper_channels = prepare_paper_channels_and_montage(raw)

raw_filt = raw_std.copy().load_data()

raw_filt.filter(
    l_freq=1.0,
    h_freq=30.0,
    picks="eeg",
    verbose=True
)

print(raw_filt)

def find_aux_channels(raw, keywords):
    """
    채널명 안에 keywords 중 하나가 포함되는 모든 채널 반환
    """
    matched = []
    
    for ch in raw.ch_names:
        ch_upper = ch.upper()
        for key in keywords:
            if key.upper() in ch_upper:
                matched.append(ch)
                break
    
    return matched


ecg_channels = find_aux_channels(raw_filt, ["ECG", "EKG"])
eog_channels = find_aux_channels(raw_filt, ["EOG", "RE-A1", "LE-A2", "RE-LE", "HEOG", "VEOG", "UEOG", "DEOG"])

print("Detected ECG channels:", ecg_channels)
print("Detected EOG channels:", eog_channels)

ch_type_map = {}

for ch in ecg_channels:
    ch_type_map[ch] = "ecg"

for ch in eog_channels:
    ch_type_map[ch] = "eog"

raw_filt.set_channel_types(ch_type_map, on_unit_change="ignore")

print(ch_type_map)

from mne.preprocessing import ICA
import mne
import numpy as np

def do_ica_auto_v3(
    raw,
    n_components=15,
    random_state=97,
    max_iter="auto",
    verbose=True
):
    raw_copy = raw.copy().load_data()
    
    # ECG/EOG 채널 여러 개 탐색
    ecg_channels = find_aux_channels(raw_copy, ["ECG", "EKG"])
    eog_channels = find_aux_channels(raw_copy, ["EOG", "RE-A1", "LE-A2", "RE-LE", "HEOG", "VEOG", "UEOG", "DEOG"])
    
    # 채널 타입 지정
    ch_type_map = {}
    for ch in ecg_channels:
        ch_type_map[ch] = "ecg"
    for ch in eog_channels:
        ch_type_map[ch] = "eog"
    
    if ch_type_map:
        raw_copy.set_channel_types(ch_type_map, on_unit_change="ignore")
    
    # ICA는 EEG 채널만 사용
    eeg_picks = mne.pick_types(raw_copy.info, eeg=True, eog=False, ecg=False)
    n_eeg = len(eeg_picks)
    
    if n_eeg < 2:
        raise ValueError("ICA를 수행할 EEG 채널 수가 부족합니다.")
    
    n_components_use = min(n_components, n_eeg - 1)
    
    ica = ICA(
        n_components=n_components_use,
        random_state=random_state,
        max_iter=max_iter
    )
    
    ica.fit(raw_copy, picks=eeg_picks)
    
    ecg_idx_all = []
    eog_idx_all = []
    
    # ECG component 탐색
    for ecg_ch in ecg_channels:
        try:
            ecg_idx, ecg_scores = ica.find_bads_ecg(
                raw_copy,
                ch_name=ecg_ch
            )
            ecg_idx_all.extend(ecg_idx)
            
            if verbose:
                print(f"[ICA] ECG {ecg_ch} bad components:", ecg_idx)
        except Exception as e:
            print(f"[ICA] ECG component 탐색 실패 ({ecg_ch}):", e)
    
    # EOG component 탐색: EOG 채널 2개 모두 사용
    for eog_ch in eog_channels:
        try:
            eog_idx, eog_scores = ica.find_bads_eog(
                raw_copy,
                ch_name=eog_ch
            )
            eog_idx_all.extend(eog_idx)
            
            if verbose:
                print(f"[ICA] EOG {eog_ch} bad components:", eog_idx)
        except Exception as e:
            print(f"[ICA] EOG component 탐색 실패 ({eog_ch}):", e)
    
    # 중복 제거
    ica.exclude = sorted(list(set(ecg_idx_all + eog_idx_all)))
    
    raw_ica = raw_copy.copy()
    ica.apply(raw_ica)
    
    if verbose:
        print("\n[ICA] ECG channels:", ecg_channels)
        print("[ICA] EOG channels:", eog_channels)
        print("[ICA] final exclude:", ica.exclude)
    
    return raw_ica, ica.exclude, ica

raw_ica, ica_exclude, ica = do_ica_auto_v3(
    raw_filt,
    n_components=15,
    random_state=97,
    verbose=True
)

# Fixed-length epochs over the recording, independent of task annotations.
# The band-pass filter applied before ICA remains unchanged (1–30 Hz).
if not available_paper_channels:
    raise ValueError("No recognized EEG channels are available for epoching.")

epoch_duration_sec = 10.0
eeg_for_epochs = raw_ica.copy().pick(available_paper_channels)
epochs = mne.make_fixed_length_epochs(
    eeg_for_epochs,
    duration=epoch_duration_sec,
    overlap=0.0,
    preload=True,
    reject_by_annotation=True,
    verbose=True
)
if len(epochs) < 10:
    raise ValueError(
        f"Only {len(epochs)} epochs were generated. "
        "At least 10 epochs are required for the current AutoReject CV configuration."
    )
print("Input epochs:", len(epochs))


# Preserve the original AutoReject settings; remove task-specific QC fields.
ar = AutoReject(n_jobs=1, random_state=42, verbose=True)
epochs_clean = ar.fit_transform(epochs)
reject_log = ar.get_reject_log(epochs)
bad_epoch_mask = np.asarray(reject_log.bad_epochs, dtype=bool)

epoch_start_sec = (
    epochs.events[:, 0] - raw_ica.first_samp
) / raw_ica.info["sfreq"]
qc_table = pd.DataFrame({
    "epoch_index": np.arange(len(epochs)),
    "epoch_start_sec": epoch_start_sec,
    "epoch_duration_sec": epoch_duration_sec,
    "is_bad_epoch": bad_epoch_mask,
    "used_for_analysis": ~bad_epoch_mask
})
n_bad = int(bad_epoch_mask.sum())
qc_summary = pd.DataFrame([{
    "total_epoch": int(len(epochs)),
    "bad_epoch": n_bad,
    "good_epoch": int(len(epochs_clean)),
    "bad_epoch_percent": 100.0 * n_bad / len(epochs),
    "good_epoch_percent": 100.0 * len(epochs_clean) / len(epochs)
}])
print(qc_summary.to_string(index=False))


# Optional local export of the cleaned EEG epochs and QC tables.
# These files are excluded from Git version control.
if os.environ.get("EEG_SAVE_OUTPUTS", "0") == "1":
    output_folder.mkdir(parents=True, exist_ok=True)
    epochs_clean.save(
        output_folder / "clean_eeg-epo.fif",
        overwrite=True
    )
    qc_table.to_csv(output_folder / "epoch_qc.csv", index=False)
    qc_summary.to_csv(output_folder / "qc_summary.csv", index=False)
    print(f"Outputs saved to {output_folder}")

