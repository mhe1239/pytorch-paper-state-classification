# 작업 기록 - 옵티마이저·LR 비교 셀 추가

- 일시: 2026-12-12 19:00 (KST)
- 작성자: 사용자
- 에이전트: Claude Code
- 작업 유형: 실험 설계

## 요약
- 백본(convnext_tiny)·범위(all) 확정 후 다음 단계인 옵티마이저 비교 셀을 노트북 끝(셀 26~27)에 추가했다. 학습은 실행하지 않았다(GPU 없음, 정적 확인만: `ast.parse`, JSON 라운드트립).

## 결정사항
- 옵티마이저와 lr은 묶어서 4설정(비용 축소)을 비교: sgd_base(1e-3/1e-4, 새 분할 기준선), sgd_10x(1e-2/1e-3), adamw_a(1e-4/1e-5), adamw_b(5e-4/5e-5)(AdamW는 weight_decay 0.01). adamw_c(1e-3/1e-4)는 풀 fine-tuning에 공격적이라 제외. 분할 seed 42/100/2026, 12회.
- 선정 규칙(결과 전 고정): mean 최고가 sgd_base보다 3%p 이상일 때만 교체, 1위와 1 std 안이면 기준선에 가까운 쪽. 이유: val 60장이라 3%p 안쪽은 우연.
- 스케줄러·증강은 이번 단계에서 고정(에폭 10, 스케줄러 없음).
- 튜닝 순서(사용자 결정): 옵티마이저·LR → 스케줄러 → 조명·배경 증강 맛보기(효과만 확인) → 증강 후 LR이 크게 흔들릴 때만 LR 재확인 → 증강 본 비교는 맨 끝.
- 기존 셀 번호가 밀리지 않도록 맨 끝에 추가.

## 변경 범위
- `src/models/paper_transfer_learning.ipynb` 셀 추가, `docs/02-specs.md` 규칙 1줄.
- run.json은 필드 추가만(`config`, `weight_decay`; AdamW는 `momentum`이 null).

## 리스크/이슈
- AdamW는 weight_decay 0.01, SGD는 0이라 옵티마이저 차이에 정규화 차이가 섞인다.
- 새 분할 기준 기준선이 아직 없다(sgd_base가 그 역할).
- 증강·ablation TODO(`extra-analysis.md`)는 이번 범위에 포함하지 않았다.

## 다음 작업
- 사용자가 GPU에서 셀 실행 → 결과로 규칙 적용 → 스케줄러 → 증강 ablation. 모바일 백본 후보·예산 확인.

## 참고
- 관련 문서: `docs/02-specs.md`, `261212-1330-01-model-selection-convnext.md`
