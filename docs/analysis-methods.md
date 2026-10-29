# 응급실 EEG CMD 전처리 및 분석 방법

본 문서는 [CMD EEG 전처리·분석 Notebook](../notebooks/cmd_eeg_preprocessing_analysis.ipynb)에 구현된 연구 분석 흐름을 설명합니다. 기존 코드의 내용을 기술한 것이며, 새로운 분석이나 결과 재계산을 수행한 문서는 아닙니다.

## 1. 이벤트 동기화

- EDF Annotation 인코딩 문제에 대비하여 UTF-8, CP949, EUC-KR, Latin-1 순으로 파일 읽기를 시도합니다.
- Natus 데이터는 EDF의 S/E 마커, TWin 데이터는 별도 측정 시작 시각 및 S/E 시각을 기준으로 삼습니다.
- 사전에 정리한 CMD Annotation 엑셀을 EEG 기록 시간과 일치시켜 GO/NOGO 이벤트를 추가하고, 이벤트 길이와 기록 구간을 확인합니다.

## 2. EEG 전처리와 아티팩트 처리

- 기존 T3/T4/T5/T6 표기를 포함하여 표준 10–20 시스템의 최대 **19개 채널**로 채널명을 정리합니다.
- EEG 신호에 **1–30 Hz 대역통과 필터**를 적용합니다.
- 최대 **15개 ICA 성분**을 사용하여 ECG/EOG 관련 아티팩트를 처리합니다.
- 약 **10초 CMD 구간**을 **2초 Epoch 5개**로 분할합니다.
- `autoreject`로 불량 Epoch를 평가하고 Epoch, Trial, Condition 및 GO/NOGO Pair별 사용 가능 여부를 요약합니다. QC 기준은 기존 코드에서 사용한 탐색적 기준이며 전체 환자군에 대한 보편적 기준으로 확정한 것은 아닙니다.

## 3. CMD GO/NOGO 특징 추출 및 분석

- CSD(Current Source Density, Surface Laplacian) 및 Multitaper PSD를 계산합니다.
- 코드에 정의된 **Delta (1–3 Hz), Theta (4–7 Hz), Alpha (8–13 Hz), Beta (14–30 Hz)** 대역의 Power를 추출합니다.
- 손/Trial Pair별 **Leave-One-Group-Out** 검증을 적용한 선형 SVM으로 GO/NOGO를 구분하고 AUC를 계산합니다.
- **Permutation 1,000회**에 따른 경험적 p-value를 산출하며, 기존 코드의 원래 AUC와 방향 비의존 AUC를 보고합니다.
- Higuchi Fractal Dimension, Lempel–Ziv Complexity, Permutation Entropy 및 Phase-Amplitude Coupling(PAC)을 계산합니다.
- PAC에는 10초 구간을 구성하는 2초 Epoch 5개가 모두 유효한 구간을 사용합니다.
- 대응 GO/NOGO 측정치에 대해 Wilcoxon Signed-Rank Test, Paired t-test를 수행하고 관련 검정 결과에 Benjamini–Hochberg FDR 보정을 적용합니다.

## 4. 결과 파일

분석 코드는 로컬 경로에 전처리 QC 요약표, 중간 FIF 파일, GO/NOGO 특징 및 AUC 테이블, 여러 시트로 구성된 통계 요약 Excel 파일을 저장합니다. 실제 환자별 결과 파일은 이 저장소에 포함되지 않습니다.

## 5. 구현과 확인 범위

기존 분석식과 실행 순서를 유지하기 위해 단일 Notebook 구성으로 배포했습니다. 연구진이 임상 데이터로 사용한 분석 코드를 정리한 것이며, GitHub 게시용 문서화 과정에서는 실제 환자 데이터를 통한 전체 분석 재실행은 하지 않았습니다. 정적 코드 검사와 실제 연구 결과의 검증은 서로 다릅니다.
