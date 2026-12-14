# TODO - 정규화+에폭 비교 셀 실행

- 등록 일시: 2026-12-14 (KST)
- 작성자: mhe1239
- 에이전트: Claude Code
- 진행 시점: GPU PC에서 사용자 요청 시

## 목표
- 노트북 맨 끝 "정규화 + 에폭 비교 — SGD 40에폭" 셀을 실행해 base/drop03/sd01_drop03의 20·30·40에폭 5 seed 평균 val acc와 판정을 얻는다.

## 요구사항
- 규칙은 `docs/02-specs.md`의 정규화+에폭 비교 항목 그대로(결과를 보고 바꾸지 않는다). val만 사용, test·test_new 사용 안 함.
- 결과 `src/log/runs/<시각>_reg_epochs_sgd/`와 `src/log/training.log`를 `data:` 커밋으로 올리고 결과를 docs에 기록한다.

## 선행조건
- GPU(cuda). 셀 1~2, 4~7, 11~12와 셀 21의 `make_split`·`build_model` 정의를 먼저 실행(10개 모델 비교 루프는 돌리지 않는다).
- 20 run x 40에폭이라 시간이 오래 걸린다. 중단하면 `group_dir`를 지정해 이어 할 수 있다.
