# 작업 기록 - SGD 재실행 셀 추가

> 파일명: `261214-1100-01-sgd-rerun-cells.md`

- 일시: 2026-12-14 11:00 (KST)
- 작성자: mhe1239
- 에이전트: Claude Code
- 작업 유형: 결정 + 실험 셀 추가(실행 안 함)

## 요약
- 최종 옵티마이저를 AdamW에서 SGD(momentum 0.9, 1e-3/1e-4, wd 0)로 되돌리기로 했다. 노트북 끝에 SGD 기준 셀 5쌍(마크다운+코드)을 추가했다. **이 PC에 GPU가 없어 실행하지 않았다.** 결과는 아직 없다.

## 결정사항
- 이유: 사전 규칙(3%p 이상이고 1위 1 std 밖일 때만 교체)에서 AdamW는 +4.3%p지만 1위 std(0.061) 안이라 SGD 유지였다. AdamW 채택은 사용자 결정이었고, 이번에 규칙대로 되돌린다.
- SGD가 test_new에서 seed 42 한 개 49/73(AdamW 48/73)이었다는 점은 선정 근거로 쓰지 않는다(1장 차이는 우연 범위).
- 범위는 "SGD로 전부 다시 실행": test_new 최종 평가, 스케줄러 비교, 증강 맛보기, test_new Grad-CAM·오분류 진단(셀 35 변형), 밝기 진단(셀 37 변형). 슬라이드 8~9번의 진단이 AdamW 기준이라 최종과 맞추기 위함. 기준선은 `20261212_134852_optim`의 `sgd_base`(val 0.743 ± 0.086, 5 seed) 재사용.
- test_new를 두 번째 최종 평가에 쓰는 것이므로 결과로 모델을 다시 고르지 않고, 발표에도 "두 번 평가"로 밝힌다.
- 기존 AdamW 셀(29·33·41)과 결과(test_new 0.630 ± 0.027 등)는 그대로 둔다. 새 셀은 같은 코드에서 옵티마이저·저장 폴더 접미사(`_sgd`)·run.json의 optimizer/momentum/lr만 바꿨다.

## 변경 범위
- `src/models/paper_transfer_learning.ipynb` 맨 끝에 셀 10개 추가(삭제·수정 없음): test_new 최종 평가, 스케줄러 비교, 증강 맛보기, Grad-CAM 진단(`_gradcam_new_sgd`), 밝기 진단(`_bright_diag_sgd`) 각각 SGD
- `docs/02-specs.md`: 재평가 계획 한 줄

## 리스크/이슈
- 코드는 실행하지 않았다. `ast.parse` 문법 확인과 변환 전후 diff 확인만 했다.
- 증강 셀의 wd: SGD 기준선이 wd 0이라 jit·jit_gray_blur는 wd 0, jit_wd05만 0.05(L2). AdamW 때(0.01/0.05)와 의미가 다르다.
- 슬라이드·lecture-report·최종 성능은 SGD 결과가 나오기 전이라 바꾸지 않았다.

## 다음 작업
- GPU PC에서 셀 2·5~7·11~12·21의 `make_split`/`build_model` 정의 후 새 셀 5개 실행(스케줄러 약 20분, 증강·최종 평가는 이보다 짧음 예상), 결과 커밋
- 결과를 슬라이드(4·5·6·7번), `docs/lecture-report.md`, 02-specs에 반영
