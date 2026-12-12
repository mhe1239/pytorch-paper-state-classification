# 작업 기록 - 모바일 백본 비교 결과

> 파일명: `yymmdd-HHMM-NN-작업키워드.md`

- 일시: 2026-12-12 16:38 (KST)
- 작성자: 사용자
- 에이전트: Claude Code
- 작업 유형: 실험 결과

## 요약
- 모바일 백본 4개 x {sgd_base, adamw_b} x seed 3개(총 24회, all, val만 사용)를 RTX 5070(cuda)에서 실행했다. 규칙상 후보(예산 적용 전)는 `mobilenet_v3_large|adamw_b`. 로그: `src/log/runs/20261212_154329_mobile`

## 결과 (마지막 에폭 val acc, seed 42/100/2026 평균)
| 모델 \| 설정 | mean ± std | 크기(fp32) | FLOPs | PC 추론 |
|---|---|---|---|---|
| mobilenet_v3_large \| adamw_b | 0.8000 ± 0.0333 | 16.8MB | 0.43G | 3.4ms |
| mobilenet_v3_large \| sgd_base | 0.8000 ± 0.0289 | 16.8MB | 0.43G | 3.4ms |
| efficientnet_b0 \| sgd_base | 0.7611 ± 0.0536 | 16.0MB | 0.77G | 4.5ms |
| efficientnet_b0 \| adamw_b | 0.7500 ± 0.0167 | 16.0MB | 0.77G | 4.7ms |
| regnet_y_400mf \| adamw_b | 0.7389 ± 0.0509 | 15.6MB | 0.80G | 5.0ms |
| regnet_y_400mf \| sgd_base | 0.7222 ± 0.1072 | 15.6MB | 0.80G | 4.9ms |
| mobilenet_v3_small \| sgd_base | 0.7222 ± 0.0096 | 6.1MB | 0.11G | 2.9ms |
| mobilenet_v3_small \| adamw_b | 0.6833 ± 0.0500 | 6.1MB | 0.11G | 2.8ms |

## 결정사항
- 사전 규칙(모델별 최고 설정 → 1위와 1 std 안이면 FLOPs가 작은 쪽, fp32 20MB 예산 초과 제외)을 적용한 결과 `mobilenet_v3_large|adamw_b`가 후보다. 4개 모델 모두 예산(20MB) 안이라 제외된 모델은 없다.
- 후보를 최종 확정하지는 않았다. 확정은 사용자 판단으로 남긴다.

## 변경 범위
- 노트북 코드 변경 없음. 셀 5~12(기본 학습 1회)와 셀 31(모바일 비교)을 실행하고 로그만 추가했다. 셀 21은 `make_split`, `build_model`, `infer_ms` 정의만 실행했다.
- 노트북 UI 대신 같은 셀 소스를 Python 스크립트로 순서대로 exec했고, 그림은 Agg 백엔드로 파일에만 저장했다.

## 주요 변경 파일
- `src/log/training.log`
- `src/log/runs/20261212_154119/`, `src/log/runs/20261212_154329_mobile/`

## 리스크/이슈
- mobilenet_v3_large는 두 옵티마이저가 동점(0.8000)이라 adamw_b 선택은 사실상 동률 중 규칙에 따른 선택이다. std(약 0.03)가 모델 간 차이(v3_large와 2위 약 0.04p)와 비슷해 순위가 안정적이지 않다.
- val이 train과 조명·배경이 비슷해 분포 이동에 대한 강건성은 측정하지 못한다(`docs/todo/extra-analysis.md`).
- PC(RTX 5070) 추론 시간이라 모바일 실기기 지연과 다르다.

## 다음 작업
- 모바일 백본 후보 확정(동점 옵티마이저 처리 포함)과 실기기 추론 시간 확인.
- 확정 후 test 평가는 `docs/todo/extra-analysis.md` 범위에서 진행.

## 참고
- 관련 문서: `docs/reports/261212-2100-01-aug-taste-result.md`, `docs/todo/tuning-next.md`
