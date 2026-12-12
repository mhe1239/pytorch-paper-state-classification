# 작업 기록 - seed 반복·모델 비교 셀과 재현 정보 기록

- 일시: 2026-12-12 10:55 (KST)
- 작성자: 사용자
- 에이전트: Claude Code
- 작업 유형: 기능 추가 / 결정

## 요약
- 노트북에 fine-tuning 범위 비교 × seed 3개(분할 seed 포함) 셀, 5개 모델 × head/all × seed 3개 비교 셀을 추가했다.
- 모든 `run.json`에 env, momentum, augmentation, class_counts를 기록하도록 했다.

## 결정사항
- seed마다 train/val 분할도 바꾼다: val 60장 하나에 결과가 묶이면 표준편차가 작게 나오기 때문.
- 모델 비교는 전 모델 동일 설정(SGD, lr 헤드 0.001/몸통 1e-4, 10에폭)으로 한다. 모델별 튜닝은 하지 않으므로 convnext·swin에 불리할 수 있음(한계로 인정).
- 모델 선정 규칙을 결과 보기 전에 고정했다: `02-specs.md` 참고.
- 비교 모델에 경량 모델(`mobilenet_v3_small`)을 포함한다: 추론 ms를 보기 위해.
- `torch.use_deterministic_algorithms = True`(함수를 덮어쓰는 무효 코드)를 제거하고 결정론 모드는 켜지 않는다: 연산량 증가를 피하기 위해.
- 사전학습 데이터는 ImageNet 유지.

## 변경 범위
- `src/models/paper_transfer_learning.ipynb` (셀 5, 12, 17 수정 / 셀 18~21 추가), `src/models/pythonlibs/torch_lib1/__init__.py`

## 주요 변경 파일
- 커밋: `4e8a205`, `6582be6`, `3ec7e94`, `6b87661`, `241490c`

## 리스크/이슈
- 위 셀들은 GPU가 없는 PC에서 작성해 문법 검사와 일부 단위 확인만 했고 학습 실행은 하지 않았다.
- seed 123 단일 분할 결과(val 60장): head 0.783 / last_block 0.833 / all 0.850. 차이가 작아 판단을 보류했다.

## 다음 작업
- GPU 컴퓨터에서 seed 반복·모델 비교를 실행하고 결과로 표를 채운 뒤 승자를 선정 → `todo/00-todo-list.md`
