# TODO - 정규화 비교 셀 실행

- 등록 일시: 2026-12-14 12:55 (KST)
- 작성자: mhe1239
- 에이전트: Claude Code
- 진행 시점: GPU PC에서 사용자 요청 시

## 목표
- 노트북 맨 끝 "정규화 비교 — SGD 기준" 셀을 실행해 sd01/drop03/sd01_drop03 vs base(`sgd_base`)의 3 seed 평균 val acc와 판정을 얻는다.

## 요구사항
- 규칙은 `docs/02-specs.md`의 정규화 비교 항목 그대로(결과를 보고 바꾸지 않는다). val만 사용, test·test_new 사용 안 함.
- 결과 `src/log/runs/<시각>_reg_sgd/`와 `src/log/training.log`를 `data:` 커밋으로 올리고 결과를 docs에 기록한다.

## 선행조건
- GPU(cuda). 셀 1~2, 4~7, 11~12와 셀 21의 `make_split`·`build_model` 정의를 먼저 실행(10개 모델 비교 루프는 돌리지 않는다).
- 학습 데이터 정리(`fold-data-retest.md`)가 끝나면 정리한 train으로 다시 돌려 비교한다.

## 참고
- todo-list 한 줄 요약: 정규화(stochastic depth·헤드 dropout) 비교 셀을 GPU에서 실행하고 결과 기록
