# 응급실 EEG CMD 전처리 및 분석

응급실 환자의 EEG 데이터에서 **CMD(Command-following) GO/NOGO 반응**을 분석하기 위한 Python 연구 코드 저장소입니다. 기존 연구에서 사용한 Jupyter Notebook의 전처리·품질관리·특징 추출·통계 분석 과정을 정리했습니다.

> **범위 안내:** 이 저장소는 CMD 실험 분석 코드입니다. 응급실 Routine EEG 전체 환자 코호트의 모든 분석 과정이 포함된 것은 아닙니다. 임상 데이터와 환자별 분석 결과는 제공하지 않습니다.

## 저장소 구조

```text
notebooks/
  cmd_eeg_preprocessing_analysis.ipynb  # 전처리 및 통합 분석
docs/
  analysis-methods.md                   # 분석 절차
  input-and-privacy.md                  # 입력 자료 및 보안
scripts/
  validate_notebook.py                 # 데이터 없이 수행하는 문법 점검
.github/workflows/
  notebook-check.yml                   # GitHub 자동 점검
requirements.txt                       # Python 패키지
.gitignore                             # 업로드 제외 파일
```

**주요 분석 코드:** [CMD EEG 전처리 및 분석 Notebook](notebooks/cmd_eeg_preprocessing_analysis.ipynb)

## 분석 과정

1. **EDF 및 이벤트 정렬:** EDF 파일과 사전에 작성된 CMD Annotation 엑셀의 시간을 동기화하고 S/E 및 GO/NOGO 이벤트를 정리합니다. `natus`와 `twin` 방식의 입력을 지원합니다.
2. **EEG 전처리:** 표준 10–20 채널명(최대 19개) 정리, Montage 설정, 1–30 Hz 필터링, ICA 기반 잡음 처리 및 10초 CMD 구간의 2초 Epoch 분할을 수행합니다.
3. **품질 관리(QC):** `autoreject`를 활용하여 불량 Epoch와 유효 Trial 및 GO/NOGO Pair를 평가합니다.
4. **특징 추출 및 분석:** CSD/Surface Laplacian, Multitaper PSD, 주파수 대역별 Power, GO/NOGO SVM-AUC, Permutation Test, Higuchi FD, LZC, Permutation Entropy, PAC 및 대응표본 통계 분석을 수행합니다.
5. **결과 저장:** QC 및 분석 요약 자료를 로컬 `results/` 폴더에 저장합니다.

분석 세부 사항은 [전처리 및 분석 방법](docs/analysis-methods.md)을 참고하세요.

## 설치 및 실행

Python 환경에서 다음 명령어로 필요한 패키지를 설치하고 JupyterLab을 실행합니다.

```bash
python -m pip install -r requirements.txt
jupyter lab
```

입력 자료는 각 연구 환경의 승인된 로컬 경로를 사용합니다.

**Windows PowerShell 예시**

```powershell
$env:EEG_EDF_PATH="D:\your_private_data\recording.edf"
$env:EEG_ANNOTATION_PATH="D:\your_private_data\cmd_annotations.xlsx"
$env:EEG_OUTPUT_DIR="results"
$env:EEG_ANNOTATION_MODE="natus"
$env:EEG_CHANNEL_FORMAT="nicolet"
```

**macOS/Linux 예시**

```bash
export EEG_EDF_PATH=/path/to/authorized/recording.edf
export EEG_ANNOTATION_PATH=/path/to/authorized/cmd_annotations.xlsx
export EEG_OUTPUT_DIR=results
export EEG_ANNOTATION_MODE=natus
export EEG_CHANNEL_FORMAT=nicolet
```

- `EEG_ANNOTATION_MODE=natus`: EDF 내 S/E Annotation 사용
- `EEG_ANNOTATION_MODE=twin`: 별도의 측정 시작 및 S/E 시각 사용. `TWIN_RECORDING_START`, `TWIN_S_TIME`, `TWIN_E_TIME` 변수를 `HH:MM:SS.ss` 형식으로 설정
- `EEG_CHANNEL_FORMAT=nicolet` 또는 `natus`: 장비별 채널명 표준화 방식 지정

이후 [Notebook](notebooks/cmd_eeg_preprocessing_analysis.ipynb)을 열어 셀을 순서대로 실행합니다. 입력 Annotation 파일은 사전에 이벤트 정렬 및 주석 처리가 완료된 `.xlsx` 파일이어야 하며, 생성하는 선행 과정은 현재 노트북에 포함되어 있지 않습니다. 필수 필드와 유의사항은 [입력 자료 안내](docs/input-and-privacy.md)에 정리했습니다.

## 코드 및 재현성 안내

- 연구 중 사용한 분석 흐름을 공유하기 위해 기존 노트북의 계산 순서와 변수 의존성을 유지했습니다.
- GitHub 게시 과정에서 실행 출력과 개인 PC의 절대경로, 환자별 입력 정보를 제거했습니다.
- 이번 문서 정리 과정에서 환자 데이터를 이용한 전체 분석을 다시 실행하지는 않았습니다.
- 원본에 의존성 버전이 특정되어 있지 않아 `requirements.txt`에 패키지명을 기재했습니다. 논문용 재현성 자료로 확정할 때 검증에 사용한 버전 정보가 필요합니다.

**데이터 없이 수행하는 소스 점검**

```bash
python scripts/validate_notebook.py
```

GitHub Actions는 Python 코드 문법 및 Notebook 형식을 자동 점검합니다. 이는 임상 분석 결과의 수치적 재검증을 의미하지 않습니다.

## 데이터 공개 및 개인정보 보호

환자 EDF, 환자 식별 정보, Annotation 엑셀, 환자별 특징·결과 테이블 등은 저장소에 포함하지 않습니다. 현재 저장소는 Private입니다. 외부 공개와 라이선스·인용 정보는 연구 책임자 및 소속 기관의 정책에 따라 확정합니다.
