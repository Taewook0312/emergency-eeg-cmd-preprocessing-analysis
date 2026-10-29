# 입력 자료 및 개인정보 보호

이 저장소의 노트북은 접근 권한이 있는 임상 EDF 파일과 사전에 작성된 CMD 이벤트 Annotation 엑셀을 사용합니다. **저장소에는 코드와 설명만 포함되며 원본 EEG나 환자별 결과를 제공하지 않습니다.**

## 환경 변수

| 환경 변수 | 설명 |
| --- | --- |
| `EEG_EDF_PATH` | 로컬 EDF 파일 경로 |
| `EEG_ANNOTATION_PATH` | CMD 이벤트 Annotation `.xlsx` 파일 경로 |
| `EEG_OUTPUT_DIR` | 분석 결과 저장 폴더 (기본값: `results`) |
| `EEG_ANNOTATION_MODE` | `natus`: EDF 내 S/E 마커, `twin`: 별도 기록 시각 사용 |
| `EEG_CHANNEL_FORMAT` | `nicolet` 또는 `natus` 채널명 처리 방식 |
| `TWIN_RECORDING_START` | TWin 녹화 시작 시각 (`HH:MM:SS.ss`) |
| `TWIN_S_TIME` | TWin S 마커 시각 (`HH:MM:SS.ss`) |
| `TWIN_E_TIME` | TWin E 마커 시각 (`HH:MM:SS.ss`) |

## Annotation 파일

입력 엑셀에는 이벤트 시각의 정렬과 주석 정리가 선행되어 있어야 합니다. Notebook에서 사용하는 열에는 `Name`, `Name_clean`, `mark_clean`, `row_type`, `record_in_rel_sec`, `event_start_sec`, `event_end_sec`, `cmd_annotation`, `hand`, `condition`, `go_nogo`, `trial_num` 등이 있습니다.

CMD 이벤트 이름은 `CMD_R_GO_T01`, `CMD_R_NOGO_T01`과 같은 형식을 사용합니다. 원시 이벤트 기록을 이 엑셀로 만드는 선행 단계는 현재 업로드된 Notebook에 포함되어 있지 않습니다.

## 공개 시 주의사항

- 원본 EDF, 환자 정보, 개별 Annotation 및 결과 파일을 GitHub에 업로드하지 않습니다.
- 계정 정보, 내부망 경로, 개인 PC 절대경로 등 민감한 내용을 코드·실행 출력에 포함하지 않습니다.
- 공개 범위를 변경할 때는 현재 파일뿐 아니라 기존 Git 커밋 기록도 검토합니다.
- 자료 공유 범위와 코드 라이선스는 소속 기관 및 연구 책임자의 승인에 따릅니다.
