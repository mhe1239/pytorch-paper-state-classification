# 작업 기록 - 최종 모델 가중치 저장 (seed 42)

> 파일명: `261213-2100-01-final-weights-export.md`

- 일시: 2026-12-13 21:00 (KST)
- 작성자: mhe1239
- 에이전트: Claude Code
- 작업 유형: 실험(재현·산출물 저장)

## 요약
- 노트북 셀 38·39로 convnext_tiny|all, seed 42 모델(AdamW 최종 후보, SGD 비교용)을 같은 train으로 재학습해 `model.pth`를 저장했다.
- AdamW의 test_new 재현 확인이 48/73 = 0.6575로 기대값과 일치했다. SGD는 49/73 = 0.6712.

## 결정사항
- 셀 21은 함수 정의(`make_split`, `build_model`, `infer_ms`)만 실행했다. 이유: 아래의 10개 모델 비교 루프는 수십 분이 걸리고 불필요한 결과 폴더를 만든다.
- test_new 정확도는 재현 확인용으로만 기록하고 모델 선택에는 쓰지 않았다(셀 38 설명과 동일).
- `model.pth`(각 약 111MB)는 git에 올리지 않았다. 이유: `.gitignore`(`*.pth`)에 걸리고, GitHub 단일 파일 한도(100MB)를 넘는다.

## 변경 범위
- 학습은 GPU(cuda) PC에서 임시 스크립트(셀 1·2·4~7·9~12 + 셀 21 정의 + 셀 39)로 실행했다. 노트북은 수정하지 않았다.
- 푸시: `06a2786`(`origin/main`). 로그와 `run.json`만 포함.

## 주요 변경 파일
- `src/log/training.log`
- `src/log/runs/20261213_205107_export/adamw_s42/run.json`
- `src/log/runs/20261213_205107_export/sgd_s42/run.json`
- (로컬 전용, 미커밋) 같은 폴더의 `model.pth` 2개, VGG19 기준선 `src/log/runs/20261213_204857/`

## 리스크/이슈
- `model.pth`는 USB·클라우드로 직접 옮겨야 한다.
- 셀 10~12가 VGG19 기준선을 다시 학습해 `runs/20261213_204857/`가 하나 더 생겼다(미커밋, 지장 없음).
- 이 실행은 노트북 UI가 아닌 스크립트 실행이라 커널(`CV_venv`) 일치는 확인하지 않았다.

## 다음 작업
- 가중치를 받을 PC에서 `build_model('convnext_tiny', 'all', 42)` 후 `load_state_dict`로 불러와 48/73 재현 여부를 확인한다.

## 참고
- 관련 문서: `src/models/paper_transfer_learning.ipynb` 셀 38·39
