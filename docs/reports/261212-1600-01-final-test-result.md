# 작업 기록 - 최종 test 평가 결과

- 일시: 2026-12-12 16:00 (KST)
- 작성자: 사용자
- 에이전트: Claude Code
- 작업 유형: 실험

## 요약
- 세션 단위로 분리한 test(76장: crumpled 39, flat 37)에서 convnext_tiny|all을 seed 3개로 1회씩 평가했다. **test acc 0.846 ± 0.033.** val 0.944에서 약 10pp 하락.
- 결과 폴더: `src/log/runs/20261212_125618_final_test` (커밋 `0a60251`, dirty 아님, n_train 198)

## 결정사항
- 최종 성능은 test 0.846 ± 0.033으로 보고한다. val 점수(0.944)는 최종 성능으로 쓰지 않는다.
- 모델 선정(convnext_tiny|all)은 유지한다. test 점수로 모델을 다시 고르지 않는 규칙을 지킨다.

## 결과
| seed | test acc | crumpled recall | flat recall | 혼동행렬 [crumpled, flat] |
|---|---|---|---|---|
| 42 | 0.842 | 0.872 | 0.811 | [[34,5],[7,30]] |
| 100 | 0.816 | 0.641 | 1.000 | [[25,14],[0,37]] |
| 2026 | 0.882 | 0.821 | 0.946 | [[32,7],[2,35]] |

## 변경 범위
- 문서만 변경(보고서 추가, TODO 갱신). 결과 파일은 GPU PC에서 푸시된 것.

## 리스크/이슈
- seed 100은 crumpled 14장을 flat으로 오분류(recall 0.641). VGG19-BN val에서 보인 낮은 crumpled recall과 비슷한 패턴.
- 가설(미확인): test crumpled 39장 중 32장은 19시대 촬영이고 train도 crumpled 대부분 19시대, flat은 17시대라 조명·시간대를 단서로 썼을 수 있다.
- test 76장이라 1장 = 1.3pp. seed 3개 std 3.3pp.

## 다음 작업
- 오분류 이미지 Grad-CAM 확인(`extra-analysis.md`), train/val 세션 단위 분할(`group-split-test-set.md`), 두 클래스를 같은 조건에서 새로 촬영

## 참고
- 관련 문서: `docs/reports/261212-1500-01-test-split-final-cell.md`, `docs/02-specs.md`
